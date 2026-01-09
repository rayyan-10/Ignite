from app.guardrails.wrapper import guarded

@guarded
def calendar_agent(state):
    state["response"] = "Task added to your calendar."
    return state
