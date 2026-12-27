import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    openai_model: str


def get_settings() -> Settings:
    openai_api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not openai_api_key or openai_api_key == "your_openai_api_key_here":
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Copy .env.example to .env "
            "and set a valid API key."
        )

    openai_model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
    if not openai_model:
        openai_model = "gpt-4o-mini"

    return Settings(openai_api_key=openai_api_key, openai_model=openai_model)
