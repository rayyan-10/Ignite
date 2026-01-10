from app.llm.client import LLMClient
from app.state.schema import AgentState
from app.guardrails.wrapper import guarded


class HealthAgent:
    def __init__(self):
        self.llm = LLMClient()

    @guarded
    def process(self, state: AgentState) -> AgentState:
        answer = self.llm.chat(
            [
                {"role": "system", "content": "Provide general health education."},
                {"role": "user", "content": state["user_input"]},
            ]
        ).strip()

        return {
            **state,
            "response": answer,
        }
