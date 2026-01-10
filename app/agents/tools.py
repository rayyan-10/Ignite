from typing import Any, Dict, List, Callable

from app.state.schema import AgentState


# -----------------------------
# Tool Definitions (LLM-visible)
# -----------------------------
class ToolRegistry:
    """
    Registry of tools exposed to the LLM.
    Tools here are DEFINITIONS ONLY.
    Execution is handled by the supervisor.
    """

    @staticmethod
    def definitions() -> List[Dict[str, Any]]:
        return [
            {
                "type": "function",
                "function": {
                    "name": "fetch_logs",
                    "description": "Retrieve recent health logs for the user (read-only).",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "days": {
                                "type": "integer",
                                "description": "Number of past days to retrieve logs for.",
                                "default": 7,
                            }
                        },
                        "required": [],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "add_calendar_event",
                    "description": "Add a reminder or task to the user's calendar.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {
                                "type": "string",
                                "description": "Event title.",
                            },
                            "date": {
                                "type": "string",
                                "description": "Event date in ISO format (YYYY-MM-DD).",
                            },
                        },
                        "required": ["title", "date"],
                    },
                },
            },
        ]


# -----------------------------
# Tool Execution (Supervisor-only)
# -----------------------------
class ToolExecutor:
    """
    Executes tools after supervisor approval.
    LLM NEVER calls these directly.
    """

    @staticmethod
    def execute(
        tool_name: str,
        args: Dict[str, Any],
        state: AgentState,
    ) -> Dict[str, Any]:
        if tool_name == "fetch_logs":
            return ToolExecutor._fetch_logs(args, state)

        if tool_name == "add_calendar_event":
            return ToolExecutor._add_calendar_event(args, state)

        raise ValueError(f"Unknown tool: {tool_name}")

    # -------------------------
    # Tool implementations
    # -------------------------
    @staticmethod
    def _fetch_logs(args: Dict[str, Any], state: AgentState) -> Dict[str, Any]:
        days = int(args.get("days", 7))

        # Placeholder (DB integration happens elsewhere)
        return {
            "tool": "fetch_logs",
            "days": days,
            "logs": state.get("logs") or {},
        }

    @staticmethod
    def _add_calendar_event(args: Dict[str, Any], state: AgentState) -> Dict[str, Any]:
        title = args["title"]
        date = args["date"]

        # Mock calendar integration
        return {
            "tool": "add_calendar_event",
            "status": "scheduled",
            "title": title,
            "date": date,
        }


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    print("LLM-visible tool definitions:")
    for tool in ToolRegistry.definitions():
        print(tool["function"]["name"])

    state: AgentState = {
        "conversation_id": "demo",
        "logs": {"bp": [120, 118, 122]},
    }

    result = ToolExecutor.execute(
        "fetch_logs",
        {"days": 3},
        state,
    )

    print("\nTool execution result:")
    print(result)


if __name__ == "__main__":
    main()
