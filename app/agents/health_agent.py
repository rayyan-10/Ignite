from app.guardrails.wrapper import guarded
from app.rag.retriever import retrieve
from langchain.llms import OpenAI

llm = OpenAI()

@guarded
def health_agent(state):
    context = retrieve(state["user_input"])
    state["health_context"] = context
    state["response"] = llm(context)
    return state
