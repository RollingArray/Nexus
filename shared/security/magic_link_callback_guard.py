"""Process-wide coordination for concurrent magic-link callbacks."""

import threading

LOCK = threading.Lock()
COMPLETED_FINGERPRINTS: set[str] = set()
MAX_COMPLETED_FINGERPRINTS = 256
