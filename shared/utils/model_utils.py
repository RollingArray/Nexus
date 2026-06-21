# ============================================================
# MODEL VERSION
# ============================================================

def format_model_version(
    created_at: str
) -> str:

    date_part, time_part = (
        created_at.split("_")
    )

    return (
        f"{date_part.replace('-', '.')}"
        f"."
        f"{time_part.replace('-', '')}"
    )