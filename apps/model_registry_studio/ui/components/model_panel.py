"""
Model Panel Component

Author:
-------
Ranjoy Sen

Purpose:
--------
Displays comprehensive model
diagnostics and evaluation
artifacts for a selected
registered model.

Features:
---------
- Model performance metrics
- Confusion matrix
- ROC curve
- Precision-Recall curve
- Feature importance
- Confidence bands
- Model configuration
- Training metadata

"""

import streamlit as st

from shared.config.constants import (
    MATERIAL_ICONS
)

from shared.ui.components.metrics import (
    render_metrics
)

from shared.ui.components.confusion_matrix import (
    render_confusion_matrix
)

from shared.ui.components.roc_curve import (
    render_roc_curve
)

from shared.ui.components.pr_curve import (
    render_pr_curve
)

from shared.ui.components.feature_importance import (
    render_feature_importance
)

from shared.ui.components.confidence_bands import (
    render_confidence_bands
)


# ============================================================
# MODEL PANEL
# ============================================================

def render_model_panel(

    model_name,

    metadata

):

    if not metadata:

        st.info(

            "No model selected",

            icon=MATERIAL_ICONS["info"]
        )

        return

    with st.container(border=True):

        st.markdown(

            f"#### 🧠 {model_name}"
        )

        render_metrics(

            metadata["metrics"]
        )

        plots = metadata.get(
            "diagnostics"
        )

        if plots:

            # ====================================================
            # CONFUSION MATRIX
            # ====================================================

            if "confusion_matrix" in plots:

                render_confusion_matrix(

                    plots[
                        "confusion_matrix"
                    ]
                )

            # ====================================================
            # ROC CURVE
            # ====================================================

            if "roc" in plots:

                roc = plots["roc"]

                render_roc_curve(

                    (

                        roc["fpr"],

                        roc["tpr"],

                        roc["auc"]

                    )

                )

            # ====================================================
            # PRECISION RECALL CURVE
            # ====================================================

            if "pr" in plots:

                pr = plots["pr"]

                render_pr_curve(

                    (

                        pr["precision"],

                        pr["recall"]

                    )

                )

            # ====================================================
            # FEATURE IMPORTANCE
            # ====================================================

            if "features" in plots:

                render_feature_importance(

                    plots[
                        "features"
                    ]
                )

            # ====================================================
            # CONFIDENCE BANDS
            # ====================================================

            if "confidence_bands" in plots:

                render_confidence_bands(

                    plots[
                        "confidence_bands"
                    ]
                )

        # ========================================================
        # MODEL DETAILS
        # ========================================================

        with st.expander(

            "⚙️ Model Details"
        ):

            st.markdown(

                "##### ➤ Training Data"
            )

            st.json(

                metadata.get(

                    "training_data",

                    {}
                )
            )

            left_column, right_column = st.columns(
                2
            )

            with left_column:

                st.markdown(

                    "##### ➤ Model Params"
                )

                st.json(

                    metadata.get(

                        "model_params",

                        {}
                    )
                )

            with right_column:

                st.markdown(

                    "##### ➤ Vectorizer Params"
                )

                st.json(

                    metadata.get(

                        "vectorizer_params",

                        {}
                    )
                )