from typing import TypedDict, List


class AgentState(TypedDict):
    """State schema for the multi-agent workflow."""
    
    task: str
    plan: str
    draft: str
    critique: str
    content: List[str]
    revision_number: int
    max_revisions: int
