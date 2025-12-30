from langchain_core.messages import AIMessage
from app.llm import get_llm
from app.state import AgentState

llm = get_llm()

def planner_node(state: AgentState):
    prompt = f"Create a simple learning plan to explain: {state['topic']}"
    response = llm.invoke(prompt)

    return {
        "plan": response.content,
        "messages": state["messages"] + [AIMessage(content=response.content)],
        "step_count": state["step_count"] + 1
    }
