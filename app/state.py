from typing import TypedDict, List
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    topic: str
    messages: list[BaseMessage]
    plan: str | None
    explanation: str | None
    critique: str | None
    retrieved_docs: str | None 
    definitions: str | None  
    user_feedback: str | None
    step_count: int



