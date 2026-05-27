"""Versioned, typed, hot-swappable prompt registry."""

from app.prompts.schema import PromptSpec
from app.prompts.templates import (
    GRADING_PROMPT_V1,
    REWRITING_PROMPT_V1,
    ROUTING_PROMPT_V1,
    SYSTEM_PROMPT_V1,
)

PROMPT_REGISTRY: dict[tuple[str, str], PromptSpec] = {
    ("default-system", "v1"): PromptSpec(
        key="default-system",
        kind="system",
        version="v1",
        template=SYSTEM_PROMPT_V1,
    ),
    ("query-routing", "v1"): PromptSpec(
        key="query-routing",
        kind="routing",
        version="v1",
        template=ROUTING_PROMPT_V1,
    ),
    ("document-grading", "v1"): PromptSpec(
        key="document-grading",
        kind="grading",
        version="v1",
        template=GRADING_PROMPT_V1,
    ),
    ("query-rewriting", "v1"): PromptSpec(
        key="query-rewriting",
        kind="rewriting",
        version="v1",
        template=REWRITING_PROMPT_V1,
    ),
}


def get_prompt(key: str, version: str = "v1") -> PromptSpec:
    return PROMPT_REGISTRY[(key, version)]
