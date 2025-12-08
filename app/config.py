from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="ROUTER_", extra="ignore")

    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/router"
    simple_model: str = "phi-3-mini"
    medium_model: str = "llama-3-70b"
    premium_model: str = "gpt-4o"
    baseline_cost_per_1k_tokens: float = 5.0  # Baseline cost of GPT-4o for savings estimation


settings = Settings()
