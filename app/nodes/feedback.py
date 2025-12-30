from langchain_core.messages import AIMessage
from app.state import AgentState

def feedback_node(state: AgentState):
    if state.get("user_feedback"):
        return {}

    question = "Is this explanation clear? Reply YES or NO."
    return {
        "messages": state["messages"] + [AIMessage(content=question)],
        "step_count": state["step_count"] + 1
    }