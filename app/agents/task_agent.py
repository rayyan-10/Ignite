from app.llm.client import LLMClient
from app.state.schema import AgentState
from app.guardrails.wrapper import guarded


class TaskAgent:
    """
    Generates simple, non-medical daily health tasks.
    """

    def __init__(self) -> None:
        self.llm = LLMClient()

    @guarded
    def process(self, state: AgentState) -> AgentState:
        user_input = state.get("user_input", "")
        emotion = state.get("emotion", "neutral")

        res = self.llm.chat(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a healthcare support assistant.\n"
                        "Create ONE simple, non-medical daily task.\n"
                        "Do NOT provide diagnosis, medication, or treatment advice.\n"
                        "Be gentle and supportive."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Emotion: {emotion}\nRequest: {user_input}",
                },
            ]
        )

        task = res.choices[0].message.content.strip()

        return {
            **state,
            "tasks": [task],
            "response": task,
        }
