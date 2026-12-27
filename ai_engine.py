from openai import OpenAI
from typing import Iterable

from config import get_settings


settings = get_settings()
client = OpenAI(api_key=settings.openai_api_key)


def ask_ai(question: str | Iterable[dict[str, str]]) -> str:
    if isinstance(question, str):
        history = [{"role": "user", "content": question}]
    else:
        history = [
            {"role": message["role"], "content": str(message["content"])}
            for message in question
            if message.get("role") in {"user", "assistant"}
            and isinstance(message.get("content"), str)
        ]

    if not history:
        return ""

    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI business assistant. Provide clear, "
                    "practical, and actionable advice."
                ),
            },
            *history,
        ],
    )

    answer = response.choices[0].message.content
    return answer or ""
