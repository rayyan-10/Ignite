from app.graph.workflow import build_graph
from app.extraction.intent_emotion import IntentEmotionExtractor
from app.memory.short_term import ShortTermMemory
from app.memory.long_term import LongTermMemory
from app.state.schema import AgentState


def run() -> None:
    print("Healthcare Agentic Assistant (type 'exit' to quit)\n")

    # -----------------------------
    # System initialization
    # -----------------------------
    graph = build_graph()
    extractor = IntentEmotionExtractor()

    long_term_memory = LongTermMemory()

    conversation_id = "cli_session"
    short_term_memory = ShortTermMemory(conversation_id=conversation_id)

    # -----------------------------
    # Main interaction loop
    # -----------------------------
    while True:
        user_input = input("User: ").strip()

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit"}:
            print("Exiting. Take care.")
            break

        # -------------------------
        # Initialize state
        # -------------------------
        state: AgentState = {
            "conversation_id": conversation_id,
            "user_input": user_input,
        }

        # -------------------------
        # Intent + emotion extraction
        # -------------------------
        state = extractor.update_state(state)

        # -------------------------
        # Run agentic graph
        # -------------------------
        result: AgentState = graph.invoke(state)

        response = result.get("response", "")

        # -------------------------
        # Memory updates
        # -------------------------
        short_term_memory.add("user", user_input)

        if response:
            short_term_memory.add("assistant", response)

        # Long-term memory writes are explicit and conservative
        if result.get("care_goals"):
            long_term_memory.write(
                conversation_id,
                {"care_goals": result["care_goals"]},
            )

        # -------------------------
        # Output
        # -------------------------
        print(f"AI: {response}\n")

        # -------------------------
        # Escalation handling
        # -------------------------
        if result.get("escalation_required"):
            print(
                "Note: This situation may require attention from a healthcare professional.\n"
            )


if __name__ == "__main__":
    run()
