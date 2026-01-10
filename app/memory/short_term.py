from typing import List, Dict, Literal
from datetime import datetime, timedelta

from app.config import settings

Role = Literal["system", "user", "assistant"]


class ShortTermMemory:
    """
    Ephemeral conversation-scoped memory.
    """

    def __init__(
        self,
        *,
        conversation_id: str,
        max_items: int = 5,
        ttl_seconds: int | None = None,
    ):
        self.conversation_id = conversation_id
        self.max_items = max_items
        self.ttl_seconds = (
            ttl_seconds
            if ttl_seconds is not None
            else settings.SHORT_TERM_MEMORY_TTL_SECONDS
        )
        self._buffer: List[Dict[str, object]] = []

    def add(self, role: Role, content: str) -> None:
        self._buffer.append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.utcnow(),
            }
        )
        self._evict()

    def get(self) -> List[Dict[str, str]]:
        self._evict()
        return [
            {"role": item["role"], "content": item["content"]}
            for item in self._buffer
        ]

    def clear(self) -> None:
        self._buffer.clear()

    def _evict(self) -> None:
        now = datetime.utcnow()
        if self.ttl_seconds:
            cutoff = now - timedelta(seconds=self.ttl_seconds)
            self._buffer = [
                item for item in self._buffer if item["timestamp"] >= cutoff
            ]
        if len(self._buffer) > self.max_items:
            self._buffer = self._buffer[-self.max_items :]
