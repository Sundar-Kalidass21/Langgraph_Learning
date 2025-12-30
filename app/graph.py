from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.nodes.planner import planner_node
from app.nodes.executor import executor_node
from app.nodes.critic import critic_node
from app.nodes.feedback import feedback_node
from app.nodes.router import router
from app.nodes.retriever import retriever_node

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("executor", executor_node)
    graph.add_node("critic", critic_node)
    graph.add_node("feedback", feedback_node)
    graph.add_node("retriever", retriever_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "retriever")
    graph.add_edge("retriever", "executor")
    graph.add_edge("executor", "critic")
    graph.add_edge("critic", "feedback")

    graph.add_conditional_edges(
        "feedback",
        router,
        {
            "executor": "executor",
            "feedback": "feedback",
            END: END,
        },
    )

    return graph.compile()
