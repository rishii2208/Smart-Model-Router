from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from app.clients.base import ModelClient
from app.router_agent import DifficultyTag


@dataclass(slots=True)
class RoutedModel:
    client: ModelClient
    difficulty: DifficultyTag


class ModelRouter:
    """Map classifier outputs to the appropriate downstream model."""

    def __init__(self, routes: Mapping[DifficultyTag, ModelClient]) -> None:
        self._routes = dict(routes)

    def client_for(self, tag: DifficultyTag) -> ModelClient:
        try:
            return self._routes[tag]
        except KeyError as exc:  # pragma: no cover - defensive guard
            raise ValueError(f"No model configured for tag '{tag}'.") from exc


def estimate_token_count(text: str) -> int:
    """Very rough heuristic for token estimation without a tokenizer."""
    words = [segment for segment in text.strip().split() if segment]
    return max(1, int(len(words) * 1.3))


def estimate_cost_usd(client: ModelClient, prompt_tokens: int, completion_tokens: int) -> float:
    total_tokens = prompt_tokens + completion_tokens
    usd = (total_tokens / 1_000) * client.price_per_1k_tokens
    return round(usd, ndigits=6)
