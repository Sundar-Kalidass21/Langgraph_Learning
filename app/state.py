from typing import TypedDict, List
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    topic: str
    messages: List[BaseMessage]
    plan: str | None
    explanation: str | None
    critique: str | None
    user_feedback: str | None
    step_count: int


