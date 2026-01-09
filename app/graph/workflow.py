from langgraph.graph import StateGraph
from app.state import AgentState

from app.agents.supervisor import supervisor_agent
from app.agents.health import health_agent
from app.agents.log import log_agent
from app.agents.task import task_agent
from app.agents.calendar import calendar_agent
from app.agents.motivation import motivation_agent


def build_graph():
    graph = StateGraph(AgentState)

    # Nodes
    graph.add_node("supervisor", supervisor_agent)
    graph.add_node("health_agent", health_agent)
    graph.add_node("log_agent", log_agent)
    graph.add_node("task_agent", task_agent)
    graph.add_node("calendar_agent", calendar_agent)
    graph.add_node("motivation_agent", motivation_agent)

    # Entry point
    graph.set_entry_point("supervisor")

    # Conditional routing
    graph.add_conditional_edges(
        "supervisor",
        supervisor_agent,
        {
            "health_agent": "health_agent",
            "log_agent": "log_agent",
            "task_agent": "task_agent",
            "calendar_agent": "calendar_agent",
            "motivation_agent": "motivation_agent",
        }
    )

    # End after any agent
    for node in [
        "health_agent",
        "log_agent",
        "task_agent",
        "calendar_agent",
        "motivation_agent",
    ]:
        graph.add_edge(node, "__end__")

    return graph.compile()
