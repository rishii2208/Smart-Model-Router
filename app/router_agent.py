from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

DifficultyTag = Literal[
    "simple_summarization",
    "medium_reasoning",
    "complex_code_gen",
]


@dataclass(slots=True)
class RouterAgentConfig:
    """Configuration for the heuristic classifier."""

    simple_max_tokens: int = 160
    medium_max_tokens: int = 600
    complex_keywords: tuple[str, ...] = (
        "debug",
        "optimize",
        "refactor",
        "algorithm",
        "proof",
        "complexity",
    )
    code_markers: tuple[str, ...] = ("def ", "class ", "{", "};", "</", "SELECT ")


class RouterAgent:
    """Use a lightweight heuristic to approximate the request difficulty."""

    def __init__(self, config: RouterAgentConfig | None = None) -> None:
        self.config = config or RouterAgentConfig()

    async def classify(self, prompt: str) -> DifficultyTag:
        token_guess = self._estimate_tokens(prompt)

        if self._looks_like_code(prompt) or self._contains_complex_keywords(prompt):
            return "complex_code_gen"

        if token_guess <= self.config.simple_max_tokens:
            return "simple_summarization"

        if token_guess <= self.config.medium_max_tokens:
            return "medium_reasoning"

        return "complex_code_gen"

    def _estimate_tokens(self, prompt: str) -> int:
        words = [w for w in prompt.split() if w]
        return max(1, int(len(words) * 1.3))

    def _contains_complex_keywords(self, prompt: str) -> bool:
        lowered = prompt.lower()
        return any(keyword in lowered for keyword in self.config.complex_keywords)

    def _looks_like_code(self, prompt: str) -> bool:
        return any(marker in prompt for marker in self.config.code_markers)
