"""Agent 基础边界。"""

from abc import ABC, abstractmethod

from app.agents.state import AgentState


class BaseAgent(ABC):
    """Agent 基类，后续业务 Agent 统一继承这个边界。"""

    name = "base_agent"

    @abstractmethod
    async def run(self, state: AgentState) -> AgentState:
        """执行 Agent 流程并返回更新后的状态。"""
