"""Feedback capture linked to trace IDs."""

from observability.events import FeedbackEvent, TraceContext


class FeedbackCollector:
    def __init__(self) -> None:
        self.events: list[FeedbackEvent] = []

    def record(self, context: TraceContext, rating: int, comment: str = "") -> FeedbackEvent:
        event = FeedbackEvent(
            trace_id=context.trace_id,
            query_id=context.query_id,
            rating=rating,
            comment=comment,
        )
        self.events.append(event)
        return event
