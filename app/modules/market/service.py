"""市场行情业务服务。"""

from app.modules.market.client import MarketClient
from app.modules.market.schemas import MarketQuote


class MarketService:
    """市场行情服务，负责缓存、清洗和聚合等业务逻辑。"""

    def __init__(self, client: MarketClient) -> None:
        self._client = client

    async def get_quote(self, symbol: str) -> MarketQuote:
        """获取标准化行情数据。"""

        response = await self._client.get_quote(symbol=symbol)
        return MarketQuote(
            symbol=response.symbol,
            price=response.price,
            source=response.source,
        )
