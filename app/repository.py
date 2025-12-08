from __future__ import annotations

from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from app.models import RequestLog


async def record_request(
    session: AsyncSession,
    *,
    user_id: str | None,
    prompt: str,
    difficulty: str,
    model: str,
    prompt_tokens: int,
    completion_tokens: int,
    estimated_cost_usd: float,
    estimated_savings_usd: float | None,
    metadata: dict[str, Any] | None,
) -> None:
    """Persist the routed request audit trail."""

    entry = RequestLog(
        user_id=user_id,
        prompt=prompt,
        difficulty=difficulty,
        model=model,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        estimated_cost_usd=estimated_cost_usd,
        estimated_savings_usd=estimated_savings_usd,
        payload_metadata=metadata,
    )
    session.add(entry)
    await session.flush()
