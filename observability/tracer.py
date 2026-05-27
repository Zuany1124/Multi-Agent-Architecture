"""Per-stage tracing with trace_id/query_id propagation."""

from typing import Optional
from uuid import uuid4

from observability.events import TraceContext


class Tracer:
    def start_query(self, query_id: Optional[str] = None) -> TraceContext:
        return TraceContext(trace_id=str(uuid4()), query_id=query_id or str(uuid4()))

    def stage(self, context: TraceContext, stage: str) -> TraceContext:
        return TraceContext(trace_id=context.trace_id, query_id=context.query_id, stage=stage)
