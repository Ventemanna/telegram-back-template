from app.config import settings
from app.services.api_client import BaseAPIClient


class OpenRouterClient(BaseAPIClient):
    base_url = "https://openrouter.ai/api/v1"

    def __init__(self) -> None:
        super().__init__()
        self.default_headers = {
            "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
        }

    async def chat(
        self,
        messages: list[dict],
        model: str = "openai/gpt-4o-mini",
        temperature: float = 0.7,
    ) -> str:
        response = await self.post(
            "/chat/completions",
            json={
                "model": model,
                "messages": messages,
                "temperature": temperature,
            },
        )
        data = response.json()
        return data["choices"][0]["message"]["content"]
