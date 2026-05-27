"""Per-query cost tracking linked to trace IDs."""

from observability.events import CostEvent, TraceContext


class CostTracker:
    def __init__(self) -> None:
        self.events: list[CostEvent] = []

    def record(
        self,
        context: TraceContext,
        provider: str,
        model: str,
        input_tokens: int = 0,
        output_tokens: int = 0,
        cost_usd: float = 0.0,
    ) -> CostEvent:
        event = CostEvent(
            trace_id=context.trace_id,
            query_id=context.query_id,
            provider=provider,
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cost_usd=cost_usd,
        )
        self.events.append(event)
        return event
