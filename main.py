import asyncio
from langchain_core.messages import HumanMessage
from app.graph import build_graph

async def run():
    app = build_graph()

    state = await app.ainvoke({
        "topic": "ChatGPT",
        "messages": [HumanMessage(content="Teach me ChatGPT")],
        "plan": None,
        "explanation": None,
        "critique": None,
        "retrieved_docs": None,
        "definitions": None,
        "examples": None,
        "user_feedback": None,
        "step_count": 0,
    })

    for msg in state["messages"]:
        print(msg.content)

asyncio.run(run())
