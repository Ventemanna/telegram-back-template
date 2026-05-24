import httpx


class BaseAPIClient:
    """Async HTTP client base. Subclass and set base_url + default_headers."""

    base_url: str = ""
    default_headers: dict[str, str] = {}

    def __init__(self) -> None:
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> "BaseAPIClient":
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers=self.default_headers,
            timeout=30.0,
        )
        return self

    async def __aexit__(self, *_) -> None:
        if self._client:
            await self._client.aclose()

    async def get(self, path: str, **kwargs) -> httpx.Response:
        assert self._client, "Use as async context manager"
        response = await self._client.get(path, **kwargs)
        response.raise_for_status()
        return response

    async def post(self, path: str, **kwargs) -> httpx.Response:
        assert self._client, "Use as async context manager"
        response = await self._client.post(path, **kwargs)
        response.raise_for_status()
        return response
