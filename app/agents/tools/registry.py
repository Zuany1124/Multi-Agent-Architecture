"""Agent 工具注册表。"""

from app.agents.tools.base import BaseTool


class ToolRegistry:
    """工具注册表，按工具名称管理可调用工具。"""

    def __init__(self) -> None:
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        """注册工具实例。"""

        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool:
        """按名称获取工具。"""

        return self._tools[name]

    def list_names(self) -> list[str]:
        """列出已注册工具名称。"""

        return sorted(self._tools)
