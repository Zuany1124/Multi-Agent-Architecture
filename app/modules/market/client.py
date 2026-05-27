"""市场行情第三方 API 客户端。"""

from app.modules.market.schemas import MarketHttpResponse


class MarketClient:
    """市场行情 HTTP 客户端，负责调用第三方行情 API。"""

    async def get_quote(self, symbol: str) -> MarketHttpResponse:
        """获取单个交易标的行情。"""

        raise NotImplementedError
