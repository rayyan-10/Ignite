from typing import TypedDict, Optional, List, Dict, Literal


# -----------------------------
# Core Agent State
# -----------------------------
class AgentState(TypedDict, total=False):
    """
    Single source of truth for the entire agentic workflow.
    Every node in LangGraph MUST read/write only from this state.
    """

    # === Immutable identifiers ===
    conversation_id: str

    # === Raw user input ===
    user_input: str

    # === Extraction layer outputs ===
    intent: Optional[str]
    emotion: Optional[str]
    emotion_score: Optional[float]

    # === Retrieved / computed context ===
    health_context: Optional[str]          # RAG output (ADA/AHA, etc.)
    logs: Optional[Dict]                   # Read-only health logs
    tasks: Optional[List[str]]             # Daily care tasks

    # === Agent execution ===
    selected_agent: Optional[
        Literal[
            "health_agent",
            "log_agent",
            "task_agent",
            "motivation_agent",
            "calendar_agent",
        ]
    ]

    tool_calls: Optional[List[Dict]]        # Tool name + args
    tool_results: Optional[List[Dict]]      # Tool outputs

    # === Final response ===
    response: Optional[str]
    citations: Optional[List[str]]          # Public guideline sources

    # === Safety & governance ===
    pii_detected: Optional[bool]
    clinical_risk_flag: Optional[bool]
    escalation_required: Optional[bool]
    safety_notes: Optional[str]

    # === Memory hooks ===
    short_term_memory_key: Optional[str]
    long_term_memory_key: Optional[str]

    # === Errors ===
    error: Optional[str]


# -----------------------------
# Smoke Test
# -----------------------------
def main() -> None:
    state: AgentState = {
        "conversation_id": "demo",
        "user_input": "What should I do if my blood pressure is high?",
        "intent": None,
        "emotion": "neutral",
        "emotion_score": 0.52,
        "clinical_risk_flag": False,
    }

    # Minimal validation
    assert "conversation_id" in state
    assert "user_input" in state

    print("AgentState initialized successfully:")
    for k, v in state.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
