"""
Dataset Registry Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays active datasets and provides
dataset lifecycle actions.

Features:
---------
- Active dataset listing
- Dataset preview
- Archive dataset
- Delete dataset
- Action controls

"""

import streamlit as st
import pandas as pd

from apps.dataset_studio.core.dataset_manager import (
    get_datasets
)

from apps.dataset_studio.core.dataset_lifecycle import (
    archive_dataset
)

from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.guideline import (
    render_guideline
)

from apps.dataset_studio.core.dataset_dependency import (
    get_dataset_dependencies
)

from apps.dataset_studio.core.dataset_tag_service import (
    update_dataset_tags
)

from shared.ui.components.tag_pills import (
    render_tag_pills
)

from apps.dataset_studio.ui.components.dataset_tag_manager import (
    render_dataset_tag_manager
)

from shared.services.dialog_service import (
    open_dialog
)

from shared.config.constants import (

    DIALOG_DATASET_PREVIEW,

    DIALOG_DATASET_DELETE,

    DIALOG_DATASET_TAGS,

    MATERIAL_ICONS
)
from shared.utils.datetime_utils import (
    format_local_datetime
)

# ============================================================
# REGISTRY TABLE
# ============================================================

def render_dataset_registry():

    with st.container(border=True):

        # ====================================================
        # HEADER
        # ====================================================

        render_section_title(

            "Dataset Registry",

            "Manage active datasets available for model training and validation."
        )

        # ====================================================
        # GUIDANCE
        # ====================================================

        render_guideline(

            title="Dataset Lifecycle Actions",

            items=[
                "Preview dataset contents",
                "Delete datasets not referenced by trained models",
                "Datasets used by models are protected from deletion"
            ]
        )

        # ====================================================
        # LOAD DATASETS
        # ====================================================

        datasets = get_datasets()

        if not datasets:

            st.info(
                "No datasets available.",
                icon=MATERIAL_ICONS["info"]
            )

            return

        df_meta = pd.DataFrame(
            datasets
        )

        if "status" not in df_meta.columns:

            df_meta["status"] = "active"

        df_active = (
            df_meta[
                df_meta["status"] == "active"
            ]
            .reset_index(drop=True)
        )

        if df_active.empty:

            st.info(
                "No active datasets available.",
                icon=MATERIAL_ICONS["info"]
            )

            return

        # ====================================================
        # TABLE HEADER
        # ====================================================

        h1, h2, h3, h4, h5, h6, h7 = st.columns(
            [3, 1, 1, 2.5, 3, 1.5, 2]
        )

        h1.markdown("**Dataset**")
        h2.markdown("**Type**")
        h3.markdown("**Rows**")
        h4.markdown("**Created**")
        h5.markdown("**Tags**")
        h6.markdown("**Usage**")
        h7.markdown("**Actions**")

        st.divider()

        # ====================================================
        # TABLE ROWS
        # ====================================================

        for idx, row in df_active.iterrows():

            dependencies = get_dataset_dependencies(
                row["dataset_id"]
            )

            c1, c2, c3, c4, c5, c6, c7 = st.columns(
                [3, 1, 1, 2.5, 3, 1.5, 2]
            )

            c1.write(
                row["display_name"]
            )

            c2.write(
                row["type"]
            )

            c3.write(
                row["rows"]
            )

            c4.write(
                format_local_datetime(row["created_at"])
            )

            # ============================================
            # TAGS
            # ============================================
            tags = row.get(
                "tags",
                []
            )

            if tags:

                with c5:

                    render_tag_pills(
                        tags
                    )

            else:

                c5.caption(
                    "No Tags Found"
                )

            # ============================================
            # USAGE
            # ============================================

            if dependencies:

                c6.warning(
                    f"Used In {len(dependencies)} model(s)"
                )

            else:

                c6.caption(
                    "Unused"
                )

            # ============================================
            # ACTIONS
            # ============================================

            with c7:

                if st.button(

                    "Preview",

                    type="primary",

                    key=f"preview_{idx}",

                    use_container_width=True,

                    icon=MATERIAL_ICONS["preview"]
                ):

                    open_dialog(

                        DIALOG_DATASET_PREVIEW,

                        payload={
                            "file_path":
                                row["file_path"]
                        }
                    )

                delete_disabled = (
                    len(dependencies) > 0
                )

                if st.button(

                    "Delete",

                    type="primary",

                    key=f"delete_{idx}",

                    disabled=delete_disabled,

                    use_container_width=True,

                     icon=MATERIAL_ICONS["delete"]
                ):

                    open_dialog(

                        DIALOG_DATASET_DELETE,

                        payload={

                            "file_path":
                                row["file_path"],

                            "dataset_id":
                                row["dataset_id"],

                            "dataset_name":
                                row["name"]
                        }
                    )
                
                if st.button(

                    "Tags",

                    type="primary",

                    key=f"tags_{idx}",

                    use_container_width=True,

                    icon=MATERIAL_ICONS["add"]
                ):

                    open_dialog(

                        DIALOG_DATASET_TAGS,

                        payload={

                            "dataset_id":
                                row["dataset_id"],

                            "datasets":
                                datasets
                        }
                    )
            
            st.divider()

            

            