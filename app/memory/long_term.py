from typing import Dict, Any, Optional

from app.config import settings


# -----------------------------
# Memory Schema
# -----------------------------
ALLOWED_MEMORY_FIELDS = {
    "conditions",        # e.g., ["diabetes", "hypertension"]
    "preferences",       # e.g., {"language": "en"}
    "care_goals",        # e.g., ["improve diet", "walk daily"]
    "last_reviewed_at",  # metadata
}


class LongTermMemory:
    """
    Persistent, user-scoped memory abstraction.

    - Stores durable user context (not conversation data)
    - MUST NOT store raw PII or free-text logs
    - Backed by DB in production
    - Used only by supervisor / orchestration layer
    """

    def __init__(self) -> None:
        # In-memory fallback (dev only)
        self._store: Dict[str, Dict[str, Any]] = {}

    # -------------------------
    # Read
    # -------------------------
    def read(self, user_id: str) -> Dict[str, Any]:
        """
        Returns a COPY of the user's persistent memory.
        """
        return dict(self._store.get(user_id, {}))

    # -------------------------
    # Write / Update
    # -------------------------
    def write(self, user_id: str, data: Dict[str, Any]) -> None:
        """
        Writes allowed fields into persistent memory.
        Unknown fields are ignored.
        """
        ex
