"""Agent 图基础边界。"""

from abc import ABC, abstractmethod

from app.agents.state import AgentState


class BaseGraph(ABC):
    """图基类，负责编排多个节点或子图。"""

    name = "base_graph"

    @abstractmethod
    async def invoke(self, state: AgentState) -> AgentState:
        """执行图流程并返回最终状态。"""
