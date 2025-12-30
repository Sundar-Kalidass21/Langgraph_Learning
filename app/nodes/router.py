from langgraph.graph import END
from app.state import AgentState

MAX_STEPS = 8

def router(state: AgentState):
    if state["step_count"] >= MAX_STEPS:
        return END

    fb = (state.get("user_feedback") or "").lower()
    if fb == "no":
        return "executor"

    if fb == "yes":
        return END

    return "feedback"
