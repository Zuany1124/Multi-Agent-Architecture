"""市场行情数据结构。"""

from pydantic import BaseModel


class MarketHttpResponse(BaseModel):
    """第三方行情 API 返回结构。"""

    symbol: str
    price: float
    source: str


class MarketQuote(BaseModel):
    """Service 输出的标准行情结构。"""

    symbol: str
    price: float
    source: str
