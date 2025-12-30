from langgraph.graph import END
from app.state import AgentState

MAX_STEPS = 6

def router(state: AgentState):
    if state["step_count"] >= MAX_STEPS:
        return END

    if state["critique"] and "IMPROVE" in state["critique"]:
        return "executor"

    return END
