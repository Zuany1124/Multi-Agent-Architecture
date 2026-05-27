"""Agent 节点基础边界。"""

from abc import ABC, abstractmethod

from app.agents.state import AgentState


class BaseNode(ABC):
    """节点基类，负责单个决策步骤或工具步骤。"""

    name = "base_node"

    @abstractmethod
    async def run(self, state: AgentState) -> AgentState:
        """执行节点逻辑并返回更新后的状态。"""
