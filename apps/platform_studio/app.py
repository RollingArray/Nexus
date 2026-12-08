import sys
import os
import logging
import hashlib

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, "../../"))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from shared.config.bootstrap import bootstrap
from shared.config.path_setup import setup_project_path

setup_project_path()
bootstrap()

import streamlit as st

from apps.platform_studio.core.navigation import (
    render_navigation,
    render_selected_page,
)
from shared.services.user_context_service import UserContextService
from apps.user_studio.ui.user_screen import render_user_screen
from shared.ui.theme import apply_platform_theme
from shared.config.constants import APP_NAME
from shared.security.authentication_provider import get_authentication_service
from shared.services.activity_logger import log_activity
from shared.security.magic_link_callback_guard import (
    LOCK as MAGIC_LINK_CALLBACK_LOCK,
    COMPLETED_FINGERPRINTS,
    MAX_COMPLETED_FINGERPRINTS,
)


st.set_page_config(
    page_title=f"{APP_NAME} Platform",
    page_icon="🧠",
    layout="wide",
)

apply_platform_theme()


# Streamlit can execute overlapping script runs for the same browser URL.
# Serialize magic-link verification within this application process.


def _remove_magic_token_from_url(token: str) -> None:
    """Remove the callback token from the browser URL when it still matches."""
    try:
        if st.query_params.get("magic_token") == token:
            del st.query_params["magic_token"]
    except (KeyError, RuntimeError):
        pass


def process_magic_link_callback(
    token: str,
    user_service: UserContextService,
):
    """Verify a magic link once, despite overlapping Streamlit reruns."""
    fingerprint = hashlib.sha256(token.encode("utf-8")).hexdigest()

    # A prior run may already have completed this exact callback.
    if fingerprint in COMPLETED_FINGERPRINTS:
        _remove_magic_token_from_url(token)
        return

    # Wait briefly for an overlapping execution to finish. The second
    # execution must not independently verify or consume the same token.
    acquired = MAGIC_LINK_CALLBACK_LOCK.acquire(timeout=15)
    if not acquired:
        _remove_magic_token_from_url(token)
        logging.getLogger(__name__).warning(
            "A concurrent magic-link callback is still in progress."
        )
        return

    try:
        # Recheck after acquiring the lock. Another run may have completed
        # while this execution was waiting.
        if fingerprint in COMPLETED_FINGERPRINTS:
            _remove_magic_token_from_url(token)
            return

        stage = "authentication service initialization"

        try:
            auth_service = get_authentication_service()

            stage = "magic-link verification and AD profile retrieval"
            auth_session = auth_service.verify_magic_link(token)

            # The token has now been verified and consumed. Remove it before
            # setting the browser cookie, which may itself trigger a rerun.
            _remove_magic_token_from_url(token)

            stage = "authenticated session creation"
            user = user_service.start_authenticated_session(auth_session)

        except Exception as error:
            logging.getLogger(__name__).exception(
                "Magic-link callback failed during %s (%s)",
                stage,
                type(error).__name__,
            )
            st.session_state["auth_error"] = (
                "This sign-in link is invalid, expired, or could not be verified. "
                "Please request a new link."
            )
            return

        COMPLETED_FINGERPRINTS.add(fingerprint)
        if len(COMPLETED_FINGERPRINTS) > MAX_COMPLETED_FINGERPRINTS:
            COMPLETED_FINGERPRINTS.clear()
            COMPLETED_FINGERPRINTS.add(fingerprint)

        st.session_state["auth_notice"] = (
            "Your identity has been verified. You are now signed in."
        )

        # Audit failure must not reverse successful authentication.
        try:
            log_activity(
                event_type="user_signed_in",
                entity_type="user",
                entity_id=user.user_id,
                message=f"{user.display_name or user.email} signed in",
                actor_user_id=user.user_id,
            )
        except Exception:
            st.session_state["auth_audit_warning"] = (
                "Your sign-in succeeded, but the audit event could not "
                "be recorded. Please notify the application administrator."
            )

    finally:
        _remove_magic_token_from_url(token)
        MAGIC_LINK_CALLBACK_LOCK.release()


def main():
    # Do not restore a JWT while the user is signing out.
    if (
        st.session_state.get("auth_logout_pending")
        and not st.query_params.get("magic_token")
    ):
        render_user_screen()
        return

    # A magic-link callback starts automatically when the browser opens
    # the email link. No additional confirmation is required.
    token = st.query_params.get("magic_token")

    if token:
        st.session_state.pop("auth_logout_pending", None)

    # Constructing UserContextService no longer initializes CookieManager.
    # Cookie access is deferred until session restoration or session creation.
    user_service = UserContextService()

    if token:
        process_magic_link_callback(token, user_service)

    user = user_service.resolve_current_user()

    if user is None:
        render_user_screen()
        return

    notice = st.session_state.pop("auth_notice", None)
    if notice:
        st.success(notice)

    audit_warning = st.session_state.pop("auth_audit_warning", None)
    if audit_warning:
        st.warning(audit_warning)

    selected_page = render_navigation()

    if st.session_state.get("auth_logout_pending"):
        render_user_screen()
        return

    render_selected_page(selected_page)


if __name__ == "__main__":
    main()
