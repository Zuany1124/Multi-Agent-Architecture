"""Typed prompt registry contracts."""

from dataclasses import dataclass
from typing import Literal

PromptKind = Literal["system", "routing", "grading", "rewriting"]


@dataclass(frozen=True)
class PromptSpec:
    key: str
    kind: PromptKind
    version: str
    template: str
    owner: str = "ai-platform"
