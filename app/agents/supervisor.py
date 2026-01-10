from app.state.schema import AgentState


class SupervisorAgent:
    """
    Pure routing logic.
    NEVER returns END or state.
    """

    def decide_next(self, state: AgentState) -> str:
        intent = state.get("intent")

        if intent == "health":
            return "health"
        if intent == "log":
            return "log"
        if intent == "task":
            return "task"
        if intent == "motivation":
            return "motivation"
        if intent == "calendar":
            return "calendar"

        # IMPORTANT:
        # Return a node name, NOT END
        return "health"
