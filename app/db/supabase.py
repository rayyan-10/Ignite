from typing import List, Dict, Any

from supabase import create_client, Client

from app.config import settings
from app.db.encryption import decrypt_record


class SupabaseClient:
    """
    Low-level Supabase abstraction.
    MUST be used only by ToolExecutor or supervisor-controlled layers.
    """

    _client: Client

    def __init__(self) -> None:
        if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
            raise RuntimeError("Supabase is not configured")

        self._client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_KEY,
        )

    # -------------------------
    # Read-only operations
    # -------------------------
    def fetch_recent_logs(
        self,
        *,
        user_id: str,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Fetches recent health logs for a user.
        Read-only, decrypted, and schema-safe.
        """

        try:
            response = (
                self._client.table("health_logs")
                .select("*")
                .eq("user_id", user_id)
                .order("created_at", desc=True)
                .limit(limit)
                .execute()
            )

            data = response.data or []

            # Decrypt records defensively
            return [decrypt_record(r) for r in data]

        except Exception:
            # Fail safely: never raise raw DB errors upward
            return []
