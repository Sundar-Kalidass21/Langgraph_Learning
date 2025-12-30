from langchain_core.messages import AIMessage
from app.llm import get_llm
from app.state import AgentState

llm = get_llm()

def executor_node(state: AgentState):
    context = state.get("retrieved_docs") or "No reference material."

    prompt = f"""
    Use the following reference material to explain the topic clearly.

    REFERENCE:
    {context}

    PLAN:
    {state['plan']}
    """

    response = llm.invoke(prompt)

    return {
        "explanation": response.content,
        "messages": state["messages"] + [AIMessage(content=response.content)],
        "step_count": state["step_count"] + 1,
    }
