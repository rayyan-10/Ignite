from app.state.schema import AgentState
from app.db.supabase import SupabaseClient
from app.guardrails.wrapper import guarded


class LogAgent:
    """
    Read-only health log retrieval agent.
    """

    def __init__(self) -> None:
        try:
            self.db = SupabaseClient()
        except Exception:
            self.db = None

    @guarded
    def process(self, state: AgentState) -> AgentState:
        if not self.db:
            return {
                **state,
                "response": "Health log storage is not configured.",
            }

        user_id = state.get("conversation_id")
        logs = self.db.fetch_recent_logs(user_id)

        if not logs:
            return {
                **state,
                "logs": [],
                "response": "No recent health logs were found.",
            }

        latest = logs[0]
        summary = (
            f"Your most recent log was recorded on {latest.get('created_at')}.\n"
            f"Details:\n{latest}"
        )

        return {
            **state,
            "logs": logs,
            "response": summary,
        }
