"""
Session Cleanup Service
Author:
-------
Ranjoy Sen
Purpose:
--------
Centralizes cleanup of transient
application state during page
navigation.
Responsibilities:
-----------------
- Close active dialogs
- Clear transient session state
- Prepare the application for
 page navigation
"""

from shared.services.dialog_service import close_dialog


# ============================================================
# SESSION CLEANUP SERVICE
# ============================================================
class SessionCleanupService:
    # ========================================================
    # CLEANUP TRANSIENT STATE
    # ========================================================
    def cleanup(self, previous_page: str | None, current_page: str):
        # ====================================================
        # CLOSE ACTIVE DIALOG
        # ====================================================
        close_dialog()


# ====================================================
# FUTURE CLEANUP
# ====================================================
#
# Clear uploaded files
# Clear temporary dataframes
# Clear page cache
# Reset transient workflow state
#
