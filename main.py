from langchain_core.messages import HumanMessage
from app.graph import build_graph

app = build_graph()

# -------- RUN 1: Agent explains and asks question --------
state = app.invoke({
    "topic": "ChatGPT",
    "messages": [HumanMessage(content="Teach me ChatGPT")],
    "plan": None,
    "explanation": None,
    "critique": None,
    "user_feedback": None,
    "step_count": 0,
})

print("\n--- AGENT OUTPUT ---\n")
for msg in state["messages"]:
    print(msg.content)

# -------- RUN 2: Human replies --------
user_reply = input("\nYour answer (YES / NO): ").strip()

state = app.invoke({
    **state,
    "messages": state["messages"] + [HumanMessage(content=user_reply)],
    "user_feedback": user_reply.lower(),
})

print("\n--- FINAL STATE ---\n")
for msg in state["messages"]:
    print(msg.content)
