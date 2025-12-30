from langchain_core.messages import AIMessage
from app.llm import get_llm
from app.state import AgentState

llm = get_llm()

async def executor_node(state: AgentState):
    prompt = f"""
Explain {state['topic']} using the information below:

{state['retrieved_docs']}
"""
    response = await llm.ainvoke(prompt)

    return {
        "explanation": response.content,
        "messages": state["messages"] + [AIMessage(content=response.content)],
        "step_count": state["step_count"] + 1,
    }
