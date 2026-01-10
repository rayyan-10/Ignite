from app.llm.client import LLMClient
from app.state.schema import AgentState
from app.guardrails.wrapper import guarded


class MotivationAgent:
    """
    Provides empathetic, non-clinical emotional support.
    """

    def __init__(self) -> None:
        self.llm = LLMClient()

    @guarded
    def process(self, state: AgentState) -> AgentState:
        emotion = state.get("emotion", "neutral")
        score = state.get("emotion_score", 0.5)
        user_input = state.get("user_input", "")

        res = self.llm.chat(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an empathetic healthcare support assistant.\n"
                        "Acknowledge emotions.\n"
                        "Do NOT diagnose or give medical advice.\n"
                        "If distress seems high, gently suggest reaching out to a trusted person."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Emotion: {emotion}\n"
                        f"Intensity: {score}\n\n"
                        f"Message:\n{user_input}"
                    ),
                },
            ]
        )

        reply = res.choices[0].message.content.strip()

        return {
            **state,
            "response": reply,
        }
