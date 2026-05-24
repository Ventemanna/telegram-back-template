import logging

from sqlalchemy.ext.asyncio import async_sessionmaker

from app.config import settings
from app.repositories.whitelist_repo import WhitelistRepository
from app.services.api_client import BaseAPIClient

logger = logging.getLogger(__name__)


class WhitelistAPIClient(BaseAPIClient):
    base_url = settings.WHITELIST_API_URL


async def run(session_factory: async_sessionmaker) -> None:
    """Fetch allowed telegram_ids from external API and sync to DB."""
    logger.info("Starting whitelist sync...")
    try:
        async with WhitelistAPIClient() as client:
            response = await client.get("/")
            data: list[int] = response.json()  # adjust key if needed

        async with session_factory() as session:
            repo = WhitelistRepository(session)
            await repo.bulk_sync(data)

        logger.info("Whitelist sync completed: %d users", len(data))
    except Exception:
        logger.error("Whitelist sync failed", exc_info=True)
