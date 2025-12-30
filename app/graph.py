from langgraph.graph import StateGraph, END
from app.state import AgentState

from app.nodes.planner import planner_node
from app.nodes.retriever_defs import retriever_defs
from app.nodes.retriever_examples import retriever_examples
from app.nodes.aggregator import aggregator_node
from app.nodes.executor import executor_node
from app.nodes.critic import critic_node
from app.nodes.feedback import feedback_node
from app.nodes.router import router

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("defs", retriever_defs)
    graph.add_node("examples", retriever_examples)
    graph.add_node("aggregate", aggregator_node)
    graph.add_node("executor", executor_node)
    graph.add_node("critic", critic_node)
    graph.add_node("feedback", feedback_node)

    graph.set_entry_point("planner")

    # 🔥 PARALLEL FAN-OUT
    graph.add_edge("planner", "defs")
    graph.add_edge("planner", "examples")

    # FAN-IN
    graph.add_edge("defs", "aggregate")
    graph.add_edge("examples", "aggregate")

    graph.add_edge("aggregate", "executor")
    graph.add_edge("executor", "critic")
    graph.add_edge("critic", "feedback")

    graph.add_conditional_edges(
        "feedback",
        router,
        {
            "executor": "executor",
            "feedback": "feedback",
            END: END,
        }
    )

    return graph.compile()
