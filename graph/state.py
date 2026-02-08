from typing import TypedDict, Optional


class AgentState(TypedDict):
    input: str
    output: Optional[str]
    validation: Optional[str]
