"""工具基础类型。"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass(frozen=True)
class ToolContext:
    """工具执行上下文，保存调用所需的最小元信息。"""

    user_id: Optional[str] = None
    trace_id: Optional[str] = None
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseTool(ABC):
    """工具基类，后续 Agent 工具统一继承这个边界。"""

    name = "base_tool"
    description = ""

    @abstractmethod
    async def run(
        self, args: dict[str, Any], context: ToolContext
    ) -> dict[str, Any]:
        """执行工具并返回结构化结果。"""
