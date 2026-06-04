from functools import lru_cache

from openai import AsyncOpenAI

from app.config import settings


@lru_cache
def _get_client() -> AsyncOpenAI:
    return AsyncOpenAI(
        base_url=settings.AI_BASE_URL,
        api_key=settings.AI_API_KEY,
    )


async def classify_todo(title: str, description: str | None = None) -> str:
    client = _get_client()
    prompt = (
        f'Classify the following todo item into exactly one category '
        f'(Work, Personal, Study, Health, Finance, or Other):\n'
        f'Title: {title}\n'
    )
    if description:
        prompt += f'Description: {description}\n'

    resp = await client.chat.completions.create(
        model=settings.AI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=20,
    )
    return resp.choices[0].message.content.strip()


async def suggest_todo(title: str, description: str | None = None) -> str:
    client = _get_client()
    prompt = (
        f'Given the following todo item, suggest subtasks or a reasonable deadline:\n'
        f'Title: {title}\n'
    )
    if description:
        prompt += f'Description: {description}\n'
    prompt += '\nProvide a short, practical suggestion.'

    resp = await client.chat.completions.create(
        model=settings.AI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=300,
    )
    return resp.choices[0].message.content.strip()
