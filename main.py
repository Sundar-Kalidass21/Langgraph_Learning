from langchain_core.messages import HumanMessage
from app.graph import build_graph

app = build_graph()

result = app.invoke({
    "topic": "chatgpt",
    "messages": [HumanMessage(content="Teach me chatgpt")],
    "plan": None,
    "explanation": None,
    "critique": None,
    "step_count": 0
})

print("\n--- FINAL OUTPUT ---\n")
for msg in result["messages"]:
    print(msg.content)
