from app.guardrails.wrapper import guarded
from langchain.llms import OpenAI

llm = OpenAI()

@guarded
def task_agent(state):
    task = llm(f"Create a safe daily task based on {state['health_context']}")
    state["tasks"] = [task]
    state["response"] = task
    return state
