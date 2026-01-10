from langgraph.graph import StateGraph, END
from app.state.schema import AgentState

from app.agents.health_agent import HealthAgent
from app.agents.task_agent import TaskAgent
from app.agents.motivation_agent import MotivationAgent
from app.agents.log_agent import LogAgent
from app.agents.calendar_agent import CalendarAgent
from app.agents.supervisor import SupervisorAgent


def build_graph():
    graph = StateGraph(AgentState)

    supervisor = SupervisorAgent()

    health = HealthAgent()
    task = TaskAgent()
    motivation = MotivationAgent()
    log = LogAgent()
    calendar = CalendarAgent()

    # Register agent nodes
    graph.add_node("health", health.process)
    graph.add_node("task", task.process)
    graph.add_node("motivation", motivation.process)
    graph.add_node("log", log.process)
    graph.add_node("calendar", calendar.process)

    # Entry point
    graph.set_entry_point("health")

    # CONDITIONAL ROUTING (this is the important part)
    graph.add_conditional_edges(
        "health",
        supervisor.decide_next,
        {
            "health": END,
            "log": "log",
            "task": "task",
            "motivation": "motivation",
            "calendar": "calendar",
        },
    )

    # All others terminate safely
    graph.add_edge("log", END)
    graph.add_edge("task", END)
    graph.add_edge("motivation", END)
    graph.add_edge("calendar", END)

    return graph.compile()
