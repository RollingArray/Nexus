# shared/utils/serializer.py

import numpy as np
from datetime import datetime
import json

def dump_json_safe(data, path):
    with open(path, "w") as f:
        json.dump(to_serializable(data), f, indent=4)

def to_serializable(obj):
    """
    Recursively convert objects into JSON-serializable format.
    """

    # -----------------------------
    # NumPy types
    # -----------------------------
    if isinstance(obj, np.ndarray):
        return obj.tolist()

    if isinstance(obj, (np.float32, np.float64)):
        return float(obj)

    if isinstance(obj, (np.int32, np.int64)):
        return int(obj)

    # -----------------------------
    # Python types
    # -----------------------------
    if isinstance(obj, datetime):
        return obj.isoformat()

    if isinstance(obj, tuple):
        return [to_serializable(x) for x in obj]

    if isinstance(obj, list):
        return [to_serializable(x) for x in obj]

    if isinstance(obj, dict):
        return {k: to_serializable(v) for k, v in obj.items()}

    # -----------------------------
    # Fallback
    # -----------------------------
    try:
        return obj
    except Exception:
        return str(obj)
    