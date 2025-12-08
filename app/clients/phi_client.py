from __future__ import annotations

from app.clients.base import GenerateResult, ModelClient


class PhiClient(ModelClient):
    """Fast, low-cost model suited for lightweight prompts."""

    def __init__(self) -> None:
        super().__init__(name="phi-3-mini", price_per_1k_tokens=0.05)

    async def generate(self, prompt: str) -> GenerateResult:
        # Placeholder implementation: replace with actual provider call.
        summary = prompt.strip().splitlines()[0][:240] if prompt.strip() else ""
        text = "Phi-3-mini simulated summary: " + summary
        return GenerateResult(text=text)
