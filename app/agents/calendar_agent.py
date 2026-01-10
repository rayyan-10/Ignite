from app.state.schema import AgentState


class CalendarAgent:
    """
    Calendar integration agent.
    Currently mocked.
    Replace with Google / Outlook API later.
    """

    def process(self, state: AgentState) -> AgentState:
        tasks = state.get("tasks")

        if not tasks:
            state["response"] = "There is no task to add to your calendar."
            return state

        task = tasks[0]

        # Mock integration
        print(f"[CALENDAR] Task scheduled: {task}")

        state["response"] = (
            "Your task has been added to the calendar successfully.\n\n"
            f"Task: {task}"
        )
        return state


def main():
    agent = CalendarAgent()

    state: AgentState = {
        "user_input": "",
        "intent": "calendar",
        "emotion": "neutral",
        "emotion_score": 0.5,
        "health_context": None,
        "logs": None,
        "tasks": ["Check blood pressure in the morning"],
        "response": None,
        "conversation_id": "demo",
    }

    print(agent.process(state)["response"])


if __name__ == "__main__":
    main()
