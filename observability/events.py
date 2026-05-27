"""Shared observability event contracts."""

from dataclasses import dataclass, field
from time import time


@dataclass(frozen=True)
class TraceContext:
    trace_id: str
    query_id: str
    stage: str = "request"


@dataclass(frozen=True)
class FeedbackEvent:
    trace_id: str
    query_id: str
    rating: int
    comment: str = ""
    created_at: float = field(default_factory=time)


@dataclass(frozen=True)
class CostEvent:
    trace_id: str
    query_id: str
    provider: str
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    created_at: float = field(default_factory=time)
