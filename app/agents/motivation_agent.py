from app.guardrails.wrapper import guarded

@guarded
def motivation_agent(state):
    prefix = (
        "I understand this can feel challenging."
        if state["emotion"] in ["sadness", "fear"]
        else "You're making steady progress."
    )
    state["response"] = prefix
    return state
