"""
Date Time Utilities

Author:
-------
Ranjoy Sen

Purpose:
--------
Provides standardized UTC date and time
utilities across the DataLense platform.

Responsibilities:
-----------------
- Generate UTC timestamps
- Parse timestamps
- Format timestamps for display

Design Principles:
------------------
- Persist timestamps in UTC
- Convert to local time only for display
- Never use local system time directly
"""

from datetime import (
    datetime,
    UTC
)

# ============================================================
# CURRENT UTC DATETIME
# ============================================================

def utc_now() -> datetime:

    return datetime.now(
        UTC
    )


# ============================================================
# UTC TIMESTAMP
# ============================================================

def utc_timestamp() -> str:

    return (

        utc_now()

        .isoformat()

        .replace(

            "+00:00",

            "Z"
        )
    )

# ============================================================
# CURRENT TIMESTAMP
# ============================================================

def get_current_timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

from datetime import (
    datetime
)

# ============================================================
# FORMAT LOCAL DATETIME
# ============================================================

def format_local_datetime(

    timestamp: str

) -> str:

    return (

        datetime

        .fromisoformat(

            timestamp.replace(
                "Z",
                "+00:00"
            )
        )

        .astimezone()

        .strftime(
            "%d-%b-%Y %I:%M:%S %p"
        )
    )