from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class ConversationState:
    history: List[Dict[str, str]] = field(default_factory=list)
    active_docs: List[Dict[str, Any]] = field(default_factory=list)
    topic_embedding: List[float] | None = None
    constraints: Dict[str, Any] = field(default_factory=dict)
    summary: str = ""
