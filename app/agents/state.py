"""Agent 执行状态定义。"""

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class AgentState:
    """Agent 在一次请求内共享的最小状态。"""

    query: str
    intent: Optional[str] = None
    selected_agent: Optional[str] = None
    plan: list[str] = field(default_factory=list)
    tool_results: list[dict[str, Any]] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    answer: Optional[str] = None
