def extract_intent(text: str) -> str:
    t = text.lower()
    if "diabetes" in t or "blood pressure" in t:
        return "health_guidelines"
    if "last" in t:
        return "log_query"
    if "add" in t and "calendar" in t:
        return "calendar_update"
    if "task" in t or "routine" in t:
        return "task_generation"
    return "general"
