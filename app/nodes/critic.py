from langchain_core.messages import AIMessage
from app.llm import get_llm
from app.state import AgentState

llm = get_llm()

def critic_node(state: AgentState):
    prompt = (
        "Review the explanation below. "
        "If it is clear and sufficient, say 'GOOD'. "
        "Otherwise say 'IMPROVE' with a reason.\n\n"
        f"{state['explanation']}"
    )

    response = llm.invoke(prompt)

    return {
        "critique": response.content,
        "messages": state["messages"] + [AIMessage(content=response.content)],
        "step_count": state["step_count"] + 1
    }
