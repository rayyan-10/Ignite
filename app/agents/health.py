from app.guardrails.wrapper import guarded
from app.llm.groq_client import groq_chat

@guarded
def health_agent(state):
    prompt = f"""
    The user asked about chronic disease management.

    User input:
    {state["user_input"]}

    Provide safe, guideline-aligned advice.
    Do NOT diagnose or suggest medication changes.
    """

    state["response"] = groq_chat(
        prompt,
        system="You are a healthcare assistant following ADA and AHA guidelines."
    )
    return state
