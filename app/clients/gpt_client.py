from __future__ import annotations

from app.clients.base import GenerateResult, ModelClient


class GPTClient(ModelClient):
    """High fidelity model reserved for the hardest prompts."""

    def __init__(self) -> None:
        super().__init__(name="gpt-4o", price_per_1k_tokens=5.0)

    async def generate(self, prompt: str) -> GenerateResult:
        # Placeholder implementation: replace with actual provider call.
        text = "GPT-4o simulated deep reasoning output for prompt length=" + str(len(prompt))
        return GenerateResult(text=text)
