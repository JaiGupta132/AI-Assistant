from collections.abc import AsyncIterator

from groq import AsyncGroq

from . import config

_client = AsyncGroq(api_key=config.GROQ_API_KEY)


async def stream_reply(history: list[dict]) -> AsyncIterator[str]:
    """Yield the assistant's reply token-by-token."""
    messages = [{"role": "system", "content": config.SYSTEM_PROMPT}, *history]
    stream = await _client.chat.completions.create(
        model=config.GROQ_MODEL,
        messages=messages,
        temperature=0.6,
        max_tokens=1024,
        stream=True,
    )
    async for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content
