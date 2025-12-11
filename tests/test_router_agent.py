import pytest

from app.router_agent import DifficultyTag, RouterAgent


@pytest.mark.asyncio
async def test_short_prompt_classified_as_simple() -> None:
    agent = RouterAgent()
    prompt = "Summarise the sprint review in two sentences."

    tag: DifficultyTag = await agent.classify(prompt)

    assert tag == "simple_summarization"


@pytest.mark.asyncio
async def test_medium_prompt_length_promotes_medium_reasoning() -> None:
    agent = RouterAgent()
    prompt = " ".join(["analysis"] * 140)  # > simple threshold but < medium

    tag: DifficultyTag = await agent.classify(prompt)

    assert tag == "medium_reasoning"


@pytest.mark.asyncio
async def test_complex_keyword_promotes_complex_code_gen() -> None:
    agent = RouterAgent()
    prompt = "Please optimize the algorithm for better time complexity."

    tag: DifficultyTag = await agent.classify(prompt)

    assert tag == "complex_code_gen"


@pytest.mark.asyncio
async def test_code_marker_promotes_complex_code_gen() -> None:
    agent = RouterAgent()
    prompt = "def add(a: int, b: int) -> int:\n    return a + b"

    tag: DifficultyTag = await agent.classify(prompt)

    assert tag == "complex_code_gen"


@pytest.mark.asyncio
async def test_large_prompt_exceeds_medium_threshold() -> None:
    agent = RouterAgent()
    prompt = " ".join(["token"] * 500)  # triggers fallback to complex bucket

    tag: DifficultyTag = await agent.classify(prompt)

    assert tag == "complex_code_gen"
