import asyncio
from app.state import AgentState

async def retriever_examples(state: AgentState):
    await asyncio.sleep(1)  # simulate I/O
    return {
        "examples": f"Examples of {state['topic']}"
    }
