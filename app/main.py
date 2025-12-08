from __future__ import annotations

import structlog
from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from app.clients.gpt_client import GPTClient
from app.clients.llama_client import LlamaClient
from app.clients.phi_client import PhiClient
from app.config import settings
from app.db import get_session, init_db
from app.logging_setup import configure_logging
from app.repository import record_request
from app.router_agent import DifficultyTag, RouterAgent
from app.routing import ModelRouter, estimate_cost_usd, estimate_token_count
from app.schemas import PromptRequest, PromptResponse


logger = structlog.get_logger()


app = FastAPI(title="Cost-Control Smart Model Router", version="0.1.0")


@app.on_event("startup")
async def on_startup() -> None:
    configure_logging()
    await init_db()


router_agent = RouterAgent()
model_router = ModelRouter(
    {
        "simple_summarization": PhiClient(),
        "medium_reasoning": LlamaClient(),
        "complex_code_gen": GPTClient(),
    }
)


@app.get("/-/health")
async def healthcheck() -> dict[str, str]:
    """Basic health probe endpoint."""
    return {"status": "ok"}


@app.post("/route", response_model=PromptResponse)
async def route_prompt(
    payload: PromptRequest,
    session: AsyncSession = Depends(get_session),
) -> PromptResponse:
    bound_logger = logger.bind(user_id=payload.user_id)

    difficulty: DifficultyTag = await router_agent.classify(payload.prompt)
    client = model_router.client_for(difficulty)
    bound_logger.info("routing.decision", difficulty=difficulty, model=client.name)

    result = await client.generate(payload.prompt)

    prompt_tokens = estimate_token_count(payload.prompt)
    completion_tokens = estimate_token_count(result.text)
    estimated_cost = estimate_cost_usd(client, prompt_tokens, completion_tokens)

    baseline_cost = round(
        (prompt_tokens + completion_tokens) / 1_000 * settings.baseline_cost_per_1k_tokens,
        ndigits=6,
    )
    savings = max(0.0, baseline_cost - estimated_cost)

    await record_request(
        session,
        user_id=payload.user_id,
        prompt=payload.prompt,
        difficulty=difficulty,
        model=client.name,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        estimated_cost_usd=estimated_cost,
        estimated_savings_usd=savings if savings else None,
        metadata=payload.metadata,
    )

    bound_logger.info(
        "routing.success",
        model=client.name,
        difficulty=difficulty,
        estimated_cost_usd=estimated_cost,
        estimated_savings_usd=savings,
    )

    return PromptResponse(
        model=client.name,
        difficulty=difficulty,
        output=result.text,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        estimated_cost_usd=estimated_cost,
        estimated_savings_usd=savings if savings else None,
    )
