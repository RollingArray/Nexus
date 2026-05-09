import json
import os
import io


def load_json(path):
    """
    Safely loads JSON.
    Returns empty list if file is missing, empty, or corrupted.
    """
    if not os.path.exists(path):
        return []

    try:
        with open(path, "r") as f:
            content = f.read().strip()

            if not content:
                return []

            return json.loads(content)

    except json.JSONDecodeError:
        print(f"[WARNING] Corrupted JSON at {path}, resetting.")
        return []


def save_json(path, data):
    """
    Saves JSON data safely
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        json.dump(data, f, indent=4)

# ============================================================
# DATAFRAME TO CSV
# ============================================================

def dataframe_to_csv(
    df
):

    output = io.StringIO()

    df.to_csv(
        output,
        index=False
    )

    return output.getvalue()