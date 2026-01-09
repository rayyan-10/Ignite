def supervisor_agent(state):
    """
    Decides which agent should handle the request.
    """
    intent = state["intent"]

    if intent == "health":
        return "health_agent"
    if intent == "log":
        return "log_agent"
    if intent == "task":
        return "task_agent"
    if intent == "calendar":
        return "calendar_agent"

    return "motivation_agent"
