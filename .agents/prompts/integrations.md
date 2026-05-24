# Agent Prompt: External Integrations

You are working on external service integrations.

## HTTP Client (`app/services/api_client.py`)
`BaseAPIClient` is an async context manager wrapping `httpx.AsyncClient`.
Subclass it and set `base_url` and `default_headers`:

```python
class MyClient(BaseAPIClient):
    base_url = "https://api.example.com"
    default_headers = {"X-Api-Key": "..."}

async with MyClient() as client:
    response = await client.get("/endpoint")
```

## OpenRouter (`app/services/openrouter.py`)
```python
async with OpenRouterClient() as client:
    reply = await client.chat(
        messages=[{"role": "user", "content": "Hello"}],
        model="openai/gpt-4o-mini",
    )
```
API key is read from `settings.OPENROUTER_API_KEY`.

## Playwright (`app/services/playwright_service.py`)
Use `async_playwright()` context manager. Always `headless=True` in Docker.
Add new browser automation functions directly to this file or create separate files in `services/`.
