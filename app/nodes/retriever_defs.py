import asyncio
from app.state import AgentState

async def retriever_defs(state: AgentState):
    await asyncio.sleep(1)  # simulate I/O
    return {
        "definitions": f"Definition of {state['topic']}"
    }
