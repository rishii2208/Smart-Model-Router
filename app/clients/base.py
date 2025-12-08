from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(slots=True)
class GenerateResult:
    """Normalized response payload from a model provider."""

    text: str
    prompt_tokens: int | None = None
    completion_tokens: int | None = None


class ModelClient(ABC):
    """Abstract interface for downstream model providers."""

    def __init__(self, name: str, price_per_1k_tokens: float) -> None:
        self.name = name
        self.price_per_1k_tokens = price_per_1k_tokens

    @abstractmethod
    async def generate(self, prompt: str) -> GenerateResult:
        """Produce a completion for the supplied prompt."""
        raise NotImplementedError
