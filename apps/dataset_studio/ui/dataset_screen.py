"""
Dataset Studio UI

Features:
---------
- Upload dataset
- Validate schema
- Save with versioning
- Row-level actions (View / Archive / Delete)
- Soft delete & archive lifecycle
- Dataset preview panel
"""

import streamlit as st
import pandas as pd

from shared.preprocessing.validator import validate_dataset
from shared.config.constants import DATASET_METADATA_PATH
from shared.config.storage import load_json, save_json
from apps.dataset_studio.core.dataset_manager import (
    register_dataset,
    get_datasets
)


# ============================================================
# DATASET LIFECYCLE ACTIONS
# ============================================================

def soft_delete_dataset(file_path: str):
    """Marks dataset as deleted (soft delete)."""
    metadata = load_json(DATASET_METADATA_PATH)

    for record in metadata:
        if record["file_path"] == file_path:
            record["status"] = "deleted"

    save_json(DATASET_METADATA_PATH, metadata)


def archive_dataset(file_path: str):
    """Marks dataset as archived."""
    metadata = load_json(DATASET_METADATA_PATH)

    for record in metadata:
        if record["file_path"] == file_path:
            record["status"] = "archived"

    save_json(DATASET_METADATA_PATH, metadata)


# ============================================================
# MAIN SCREEN
# ============================================================

def render_dataset_screen():
    st.title("📂 Dataset Studio")

    col1, col2 = st.columns([1, 2])

    # ========================================================
    # LEFT PANEL — Upload
    # ========================================================
    with col1:
        st.subheader("Upload Dataset")

        # NEW: dataset type selection
        dataset_type = st.radio(
            "Select Dataset Type",
            options=["Tech Data", "No Tech Data"]
        )

        file = st.file_uploader("Upload Excel", type=["xlsx"])

        if file:
            df = pd.read_excel(file)

            missing = validate_dataset(df)

            if missing:
                st.error(f"Missing columns: {missing}")
                return

            st.success("Dataset valid")
            st.dataframe(df.head(), use_container_width=True)

            if st.button("Save Dataset"):

                record = register_dataset(
                    file=file,
                    df=df,
                    dataset_type=dataset_type   # 👈 NEW
                )

                st.success(f"Saved {record['display_name']}")
                st.rerun()

    # ========================================================
    # RIGHT PANEL — Registry
    # ========================================================
    with col2:
        st.subheader("Dataset Registry")

        st.info("""
**Actions:**
- 👁 View → Preview dataset  
- 📦 Archive → Hide from active list  
- 🗑 Delete → Soft delete (recoverable)  
""")

        datasets = get_datasets()

        if not datasets:
            st.info("No datasets available")
            return

        df_meta = pd.DataFrame(datasets)

        # Ensure status exists
        if "status" not in df_meta.columns:
            df_meta["status"] = "active"

        # Only show active datasets
        df_active = df_meta[df_meta["status"] == "active"].reset_index(drop=True)

        if df_active.empty:
            st.info("No active datasets available")
            return

        # ----------------------------------------------------
        # Table Header
        # ----------------------------------------------------
        header = st.columns([3, 2, 3, 2])
        header[0].markdown("**Name**")
        header[1].markdown("**Rows**")
        header[2].markdown("**Created At**")
        header[3].markdown("**Actions**")

        st.markdown("---")

        # ----------------------------------------------------
        # Rows
        # ----------------------------------------------------
        for idx, row in df_active.iterrows():

            cols = st.columns([3, 2, 3, 2])

            cols[0].write(row.get("display_name", row["name"]))
            cols[1].write(row["rows"])
            cols[2].write(row["created_at"])

            with cols[3]:
                b1, b2, b3 = st.columns(3)

                # 👁 VIEW
                with b1:
                    if st.button("👁", key=f"view_{idx}"):
                        st.session_state["preview_dataset"] = row["file_path"]

                # 📦 ARCHIVE
                with b2:
                    if st.button("📦", key=f"archive_{idx}"):
                        archive_dataset(row["file_path"])
                        st.success(f"{row['name']} archived")
                        st.rerun()

                # 🗑 DELETE (WITH CONFIRMATION)
                with b3:
                    if st.button("🗑", key=f"delete_{idx}"):
                        st.session_state["confirm_delete"] = row["file_path"]
                        st.session_state["delete_name"] = row["name"]

        # ====================================================
        # DELETE CONFIRMATION
        # ====================================================
        if "confirm_delete" in st.session_state:

            st.warning(
                f"Are you sure you want to delete '{st.session_state['delete_name']}'?"
            )

            c1, c2 = st.columns(2)

            if c1.button("Yes, Delete"):
                soft_delete_dataset(st.session_state["confirm_delete"])
                st.success("Dataset deleted")

                del st.session_state["confirm_delete"]
                del st.session_state["delete_name"]

                st.rerun()

            if c2.button("Cancel"):
                del st.session_state["confirm_delete"]
                del st.session_state["delete_name"]

        # ====================================================
        # DATASET PREVIEW
        # ====================================================
        if "preview_dataset" in st.session_state:

            st.markdown("## 📊 Dataset Preview")

            file_path = st.session_state["preview_dataset"]

            try:
                df_preview = pd.read_excel(file_path)

                st.dataframe(df_preview.head(50), use_container_width=True)

                st.markdown(f"""
**Rows:** {len(df_preview)}  
**Columns:** {len(df_preview.columns)}
""")

                # Optional label distribution
                if "Label" in df_preview.columns:
                    st.markdown("### Label Distribution")
                    st.bar_chart(df_preview["Label"].value_counts())

            except Exception as e:
                st.error(f"Failed to load dataset: {e}")
