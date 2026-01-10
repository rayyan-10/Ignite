import json
from typing import Tuple

from app.llm.client import LLMClient
from app.state.schema import AgentState


# -----------------------------
# Intent + Emotion Extractor
# -----------------------------
class IntentEmotionExtractor:
    """
    Deterministic intent extraction + LLM-based emotion detection.
    """

    def __init__(self) -> None:
        self._llm = LLMClient()

    # -------------------------
    # Intent (RULE-BASED)
    # -------------------------
    def extract_intent(self, text: str) -> str:
        text_l = text.lower()

        if any(k in text_l for k in ("diabetes", "blood sugar", "bp", "blood pressure")):
            return "health_agent"

        if any(k in text_l for k in ("log", "reading", "history")):
            return "log_agent"

        if any(k in text_l for k in ("routine", "task", "plan", "schedule")):
            return "task_agent"

        if any(k in text_l for k in ("sad", "worried", "anxious", "stressed")):
            return "motivation_agent"

        if any(k in text_l for k in ("calendar", "remind", "appointment")):
            return "calendar_agent"

        # Default safe fallback
        return "health_agent"

    # -------------------------
    # Emotion (LLM-based)
    # -------------------------
    def extract_emotion(self, text: str) -> Tuple[str, float]:
        """
        Returns (emotion_label, confidence_score)
        """

        prompt = (
            "You are an emotion classifier.\n"
            "Return ONLY valid JSON.\n\n"
            "Allowed emotions:\n"
            "- neutral\n"
            "- anxious\n"
            "- sad\n"
            "- frustrated\n"
            "- hopeful\n\n"
            "Score must be a float between 0.0 and 1.0.\n\n"
            'JSON schema:\n{"emotion": "<label>", "score": <float>}'
        )

        try:
            response = self._llm.chat(
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": text},
                ],
                temperature=0.0,
                max_tokens=60,
            )

            raw = response.choices[0].message.content.strip()
            data = json.loads(raw)

            emotion = data.get("emotion", "neutral")
            score = float(data.get("score", 0.5))

            # Clamp score defensively
            score = max(0.0, min(score, 1.0))

            return emotion, score

        except Exception:
            # Safe fallback
            return "neutral", 0.5

    # -------------------------
    # State Mutator (LangGraph)
    # -------------------------
    def update_state(self, state: AgentState) -> AgentState:
        """
        Extracts intent and emotion and updates AgentState.
        """
        text = state["user_input"]

        intent = self.extract_intent(text)
        emotion, score = self.extract_emotion(text)

        return {
            **state,
            "intent": intent,
            "emotion": emotion,
            "emotion_score": score,
            "selected_agent": intent,
        }


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    extractor = IntentEmotionExtractor()

    state: AgentState = {
        "conversation_id": "demo",
        "user_input": "I feel worried about my blood pressure",
    }

    updated = extractor.update_state(state)

    for k, v in updated.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
