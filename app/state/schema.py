from typing import TypedDict, Optional, List, Dict

class AgentState(TypedDict):
    user_input: str
    intent: str
    emotion: str
    emotion_score: float

    short_term_memory: List[str]

    health_context: Optional[str]
    logs: Optional[Dict]
    tasks: Optional[List[str]]

    response: Optional[str]
