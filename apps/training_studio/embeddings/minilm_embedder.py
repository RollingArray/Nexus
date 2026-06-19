"""
MiniLM Embedder

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides sentence embedding generation
using the MiniLM transformer model.

Responsibilities:
-----------------
- Load MiniLM model
- Generate embeddings
- Reuse model instance
- Provide a consistent embedding API

Used By:
--------
- Training Studio
- Validation Studio
- Prediction Studio
"""

import os
from tracemalloc import start

import torch

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from sentence_transformers import (
    SentenceTransformer
)

# ============================================================
# MODEL CACHE
# ============================================================

_MODEL = None


# ============================================================
# LOAD MODEL
# ============================================================

def get_embedding_model():

    global _MODEL

    if _MODEL is None:

        torch.set_num_threads(1)

        try:
            torch.set_num_interop_threads(1)
        except RuntimeError:
            pass

        _MODEL = SentenceTransformer(
            "all-MiniLM-L6-v2",
            device="cpu"
        )

    return _MODEL


# ============================================================
# GENERATE EMBEDDINGS
# ============================================================

def generate_embeddings(
    texts,
    status=None
):

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Loading Embedding Model ..."
        )

    model = (
        get_embedding_model()
    )

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            f"Generating Embeddings ({len(texts):,} records)"
        )

    embeddings = model.encode(
        texts,
        batch_size=16,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    # ========================================================
    # UPDATE TRAINING PROGRESS STATUS
    # ========================================================

    if status:

        status.write(
            "Embeddings Generated ..."
        )

    return embeddings