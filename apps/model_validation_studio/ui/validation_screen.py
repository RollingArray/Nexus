"""
Model Validation Screen

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides an interface for validating registered models
against user-uploaded datasets with interactive threshold tuning and risk assessment.

Features:
---------
- Model selection from registry
- Validation dataset upload
- Interactive threshold slider
- Metrics display (accuracy, precision, recall)
- Confusion matrix visualization
- Validation summary with risk and coverage
- Save validation configuration

"""

import streamlit as st
import pandas as pd
import joblib
import os
import numpy as np

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score
)

# ============================================================
# CORE
# ============================================================

from apps.model_registry_studio.core.registry_service import (
    load_registry,
    load_metadata
)

from apps.model_validation_studio.core.validation_engine import (
    evaluate_on_validation_data
)

from apps.model_validation_studio.core.validation_state import (
    save_validation_state,
    get_validation_state,
    clear_validation_state
)

from apps.model_validation_studio.core.validation_run_service import (
    create_validation_run
)

# ============================================================
# UI COMPONENTS
# ============================================================

from shared.domain.enums.validation_run_type_enum import ValidationRunTypeEnum
from shared.ui.components.section_title import (
    render_section_title
)

from shared.ui.components.metrics import (
    render_metrics
)

from shared.ui.components.confusion_matrix import (
    render_confusion_matrix,
    extract_risk_metrics
)

from apps.model_validation_studio.ui.components.validation_dataset_upload import (
    render_validation_dataset_upload
)

from apps.model_validation_studio.ui.components.threshold_slider import (
    render_threshold_slider
)

from apps.model_validation_studio.ui.components.validation_summary import (
    render_validation_summary
)

from apps.model_validation_studio.ui.components.validation_save import (
    render_validation_save
)

from shared.ui.components.page_header import (
    render_page_header
)

from shared.ui.components.page_footer import (
    render_page_footer
)

from shared.config.constants import (
    ICONS, MATERIAL_ICONS
)

from shared.services.activity_logger import (
    log_activity
)

from apps.model_validation_studio.ui.components.validation_history import (
    render_validation_history_dialog
)

from shared.utils.confusion_matrix_utils import (

    build_confusion_matrix_results,

    show_confusion_matrix_results

)

# ============================================================
# CONFIG
# ============================================================

from shared.config.constants import (
    LABEL_ORDER,
    LABELS
)

POS_LABEL = LABELS["POS"]
NEG_LABEL = LABELS["NEG"]


# ============================================================
# HELPERS
# ============================================================

def get_model_path(df, model_id):

    return df[
        df["model_id"] == model_id
    ].iloc[0]["path"]

def on_validation_model_change():

    clear_validation_state()

    # Reset threshold slider
    if "validation_threshold" in st.session_state:
        del st.session_state["validation_threshold"]

# ============================================================
# MAIN SCREEN
# ============================================================

def render_validation_screen():

    # ========================================================
    # PAGE HEADER
    # ========================================================

    render_page_header(

        title="Model Validation",

        description="""
        Assess model accuracy, confidence distribution,
        and operational risk before promoting models
        to production deployment.
        """,

        icon_name=ICONS["model_validation_studio"]
    )

    # ========================================================
    # LOAD REGISTRY
    # ========================================================

    registry = load_registry()

    if not registry:
        st.info(
            "No models available",
            icon=MATERIAL_ICONS["info"]
        )
        return

    df_registry = pd.DataFrame(registry)

    df_registry = (
        df_registry
        .sort_values(
            by="accuracy",
            ascending=False
        )
        .reset_index(drop=True)
    )

    model_display_map = {}

    for _, row in df_registry.iterrows():

        model_display_map[
            f"{row['model_id']} | {row['pipeline']}"
        ] = row["model_id"]

    # ========================================================
    # MODEL SELECTION & VALIDATION HISTORY
    # ========================================================

    
    col1, col2 = st.columns(
        [8, 2]
    )

    # ========================================================
    # MODEL SELECTION
    # ========================================================

    with col1:    
        with st.container(border=True):    
            render_section_title(

                "Model Selection",

                """
                Select a registered model
                for validation.
                """
            )

            selected_display = st.selectbox(

                "Select Model",

                list(
                    model_display_map.keys()
                ),

                key=
                    "validation_model_select",

                on_change=
                    on_validation_model_change
            )

            selected_model = model_display_map[
                selected_display
            ]
                    
            model_path = get_model_path(
                df_registry,
                selected_model
            )

            metadata = load_metadata(model_path)

            if not metadata:
                st.error(
                    "Unable to load model metadata",
                    icon=MATERIAL_ICONS["error"]
                )
                return

            feature_type = (
                metadata.get(
                    "feature_type",
                    {}
                ).get(
                    "type",
                    "tfidf"
                )
            )
    
    # ========================================================
    # VALIDATION HISTORY
    # ========================================================

    with col2:
        with st.container(border=True):
            render_section_title(

                "History",

                """
                Review previous
                validation runs.
                """
            )

            st.write("")
            st.write("")

            if st.button(

                "Open History",

                type="primary",

                use_container_width=True,

                icon=MATERIAL_ICONS["history"]
            ):

                render_validation_history_dialog()

    # ========================================================
    # DEPLOYMENT CONFIG
    # ========================================================

    deployment_config = metadata.get(
        "deployment_config",
        {}
    )

    default_threshold = deployment_config.get(
        "threshold",
        0.85
    )

    # ========================================================
    # DATASET COMPONENT
    # ========================================================

    dataset_config = (
        render_validation_dataset_upload()
    )

    if not dataset_config:
        return

    df_validation = dataset_config[
        "df"
    ]
    text_cols = dataset_config[
        "text_cols"
    ]
    target_col = dataset_config[
        "target_col"
    ]
    dataset_files = dataset_config[
        "dataset_files"
    ]

    bottom_col1, bottom_col2 = st.columns(
        [5, 5]
    )

    with bottom_col1:
        # ========================================================
        # RUN VALIDATION
        # ========================================================
        with st.container(border=True):

            render_section_title(
                "Execute Validation",
                "Runs inference once and stores results for interactive threshold tuning."
            )

            run_validation_col1, run_validation_col2 = st.columns(
                [6,4]
            )

            with run_validation_col1:
                run_validation = st.button(
                    "Run Validation",
                    type="primary",
                    use_container_width=True,
                    key="run_validation_btn",
                    icon=MATERIAL_ICONS["validation"]
                )
            
            with run_validation_col2:
                clear_results = st.button(
                    "Clear Validation",
                    type="secondary",
                    use_container_width=True,
                    key="clear_validation_btn",
                    icon=MATERIAL_ICONS["close"]
                )

            # ====================================================
            # CLEAR STATE
            # ====================================================

            if clear_results:

                clear_validation_state()

                st.toast(
                    "Validation state cleared"
                )

                st.rerun()

            # ====================================================
            # EXECUTE VALIDATION
            # ====================================================

            if run_validation:

                if not text_cols:

                    st.error(
                        "Select at least one text column",
                        icon=MATERIAL_ICONS["error"]
                    )

                    return

                if target_col not in df_validation.columns:

                    st.error(
                        "Invalid target column",
                        icon=MATERIAL_ICONS["error"]
                    )

                    return

                # ====================================================
                # VALIDATE LABEL COLUMN
                # ====================================================

                target_values = sorted(

                    set(

                        df_validation[
                            target_col
                        ]

                        .dropna()

                        .astype(str)

                        .str.strip()

                        .unique()

                    )

                )

                expected_labels = {

                    POS_LABEL,

                    NEG_LABEL
                }

                invalid_labels = [

                    label

                    for label in target_values

                    if label not in expected_labels

                ]

                if invalid_labels:

                    st.error(

                        f"""
                        The selected label column **'{target_col}'**
                        contains unsupported classification labels.

                        **Detected labels:**
                        {", ".join(target_values)}

                        **Expected labels:**
                        {POS_LABEL}, {NEG_LABEL}

                        Please update the dataset and try again.
                        """,

                        icon=MATERIAL_ICONS["error"]
                    )

                    return

                # ====================================================
                # CONTINUE VALIDATION
                # ====================================================

                # =================================================
                # LOAD MODEL
                # =================================================

                try:

                    model = joblib.load(

                        os.path.join(

                            model_path,

                            "model.pkl"
                        )
                    )

                    if feature_type == "tfidf":

                        vectorizer = joblib.load(

                            os.path.join(

                                model_path,

                                "vectorizer.pkl"
                            )
                        )

                    else:

                        vectorizer = None

                except Exception as e:

                    st.error(
                        f"Error loading model: {e}",
                        icon=MATERIAL_ICONS["error"]
                    )

                    return

                # =================================================
                # RUN INFERENCE
                # =================================================

                with st.spinner(
                    "Running validation..."
                ):

                    y_true, _, probs = (
                        evaluate_on_validation_data(
                            model,
                            vectorizer,
                            df_validation,
                            text_cols,
                            target_col,
                            feature_type=feature_type
                        )
                    )

                # =================================================
                # SAVE STATE
                # =================================================

                save_validation_state({

                    "y_true": y_true,

                    "probs": probs,

                    "model_classes": (
                        model.classes_.tolist()
                    ),

                    "model_path": model_path,

                    "metadata": metadata
                })

                st.success(
                    "Validation completed",
                    icon=MATERIAL_ICONS["success"]
                )

                st.session_state[
                    "validation_run_requested"
                ] = True

                # =================================================
                # ACTIVITY LOG
                # =================================================

                log_activity(

                    event_type=
                        "model_validated",

                    entity_type=
                        "model",

                    entity_id=
                        metadata[
                            "model_id"
                        ],

                    message=
                        (
                            f"Validated "
                            f"{metadata['model_id']}"
                        ),

                    metadata={
                        
                        "dataset_files":
                            dataset_files,

                        "pipeline":
                            metadata.get(
                                "pipeline"
                            ),

                        "model_key":
                            metadata.get(
                                "model_key"
                            ),

                        "validation_rows":
                            len(
                                df_validation
                            ),

                        "target_column":
                            target_col
                    }
                )

    with bottom_col2:
        # ========================================================
        # GET VALIDATION STATE
        # ========================================================

        validation_state = (
            get_validation_state()
        )

        if not validation_state:
            st.info(
                """
                Validation has not been executed.

                Run a validation against an external ground-truth dataset
                to assess model accuracy, automation coverage, review load,
                and operational risk before deployment.
                """,
                icon=MATERIAL_ICONS["info"]
            )
            return

        y_true = validation_state["y_true"]
        probs = validation_state["probs"]
        model_classes = (
            validation_state["model_classes"]
        )

        # ========================================================
        # THRESHOLD SLIDER
        # ========================================================

        threshold = render_threshold_slider(
            default_threshold
        )

        # ========================================================
        # THRESHOLD PREDICTIONS
        # ========================================================

        if POS_LABEL in model_classes:

            pos_index = model_classes.index(
                POS_LABEL
            )

        else:

            pos_index = 1

        pos_probs = probs[:, pos_index]

        preds = np.where(
            pos_probs >= threshold,
            POS_LABEL,
            NEG_LABEL
        )

        # ========================================================
        # BUILD RESULTS
        # ========================================================

        results_df = (

            build_confusion_matrix_results(

                df=df_validation,

                y_true=y_true,

                preds=preds,

                confidence=pos_probs,

                positive_label=POS_LABEL,

                negative_label=NEG_LABEL

            )

        )

        # ========================================================
        # METRICS
        # ========================================================

        cm = confusion_matrix(
            y_true,
            preds,
            labels=LABEL_ORDER
        )

        metrics = {

            "accuracy": accuracy_score(
                y_true,
                preds
            ),

            "precision": precision_score(
                y_true,
                preds,
                pos_label=POS_LABEL,
                zero_division=0
            ),

            "recall": recall_score(
                y_true,
                preds,
                pos_label=POS_LABEL,
                zero_division=0
            )
        }

        # ========================================================
        # RISK
        # ========================================================

        risk = extract_risk_metrics(cm)

        coverage_pct = (
            (
                preds == POS_LABEL
            ).sum()
            / len(preds)
        ) * 100

        # ========================================================
        # SAVE VALIDATION RUN
        # ========================================================

        if st.session_state.get(
            "validation_run_requested",
            False
        ):

            validation_run = (
                create_validation_run(

                    run_type=
                        ValidationRunTypeEnum.VALIDATION,

                    parent_run_id=
                        None,

                    metadata=
                        metadata,

                    dataset_files=
                        dataset_files,

                    validation_rows=
                        len(df_validation),

                    target_column=
                        target_col,

                    threshold=
                        threshold,

                    accuracy=
                        metrics["accuracy"],

                    precision=
                        metrics["precision"],

                    recall=
                        metrics["recall"],

                    risk_pct=
                        risk["risk_pct"],

                    coverage_pct=
                        coverage_pct,

                    wrong_auto=
                        risk["wrong_auto"],

                    missed_auto=
                        risk["missed_auto"]
                )
            )

            # ====================================================
            # STORE ROOT VALIDATION RUN
            # ====================================================

            st.session_state[
                "current_validation_run"
            ] = validation_run

            st.session_state[
                "current_validation_run_id"
            ] = validation_run[
                "run_id"
            ]

            st.session_state[
                "validation_run_requested"
            ] = False

        # ========================================================
        # VALIDATION METRICS
        # ========================================================

        with st.container(border=True):

            render_metrics(metrics)

        # ========================================================
        # VALIDATION SUMMARY
        # ========================================================

        render_validation_summary(
            risk,
            coverage_pct
        )

        # ========================================================
        # CONFUSION MATRIX
        # ========================================================

        selected_outcome = render_confusion_matrix(

            cm,

            interactive=True,

            key="validation_cm"
        )

        # ========================================================
        # CONFUSION MATRIX DETAILS
        # ========================================================

        show_confusion_matrix_results(

            selected_outcome,

            results_df
        )
                
        # ========================================================
        # SAVE THRESHOLD
        # ========================================================

        render_validation_save(

            model_path=
                model_path,

            metadata=
                metadata,

            threshold=
                threshold,

            risk_pct=
                risk["risk_pct"],

            coverage_pct=
                coverage_pct,

            parent_run_id=
                st.session_state.get(
                    "current_validation_run_id"
                )
        )

    # ========================================================
    # PAGE FOOTER
    # ========================================================

    render_page_footer()