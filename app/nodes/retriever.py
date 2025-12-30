from app.state import AgentState
from app.rag.retriever import get_relevant_docs

def retriever_node(state: AgentState):
    docs = get_relevant_docs(state["topic"])

    return {
        "retrieved_docs": docs,
        "step_count": state["step_count"] + 1
    }
