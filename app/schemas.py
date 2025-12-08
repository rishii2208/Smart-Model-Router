from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from app.router_agent import DifficultyTag


class PromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="User supplied prompt to route.")
    user_id: str | None = Field(default=None, description="Optional end-user identifier.")
    metadata: dict[str, Any] | None = Field(default=None, description="Optional arbitrary metadata to persist in the audit trail.")


class PromptResponse(BaseModel):
    model: str
    difficulty: DifficultyTag
    output: str
    prompt_tokens: int
    completion_tokens: int
    estimated_cost_usd: float
    estimated_savings_usd: float | None = None
