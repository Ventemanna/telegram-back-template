import logging
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, User

from app.database.session import async_session_factory
from app.repositories.whitelist_repo import WhitelistRepository

logger = logging.getLogger(__name__)


class WhitelistMiddleware(BaseMiddleware):
    """Rejects updates from users not present in the whitelist table."""

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        user: User | None = data.get("event_from_user")
        if user is None:
            return await handler(event, data)

        async with async_session_factory() as session:
            repo = WhitelistRepository(session)
            allowed = await repo.is_allowed(user.id)

        if not allowed:
            logger.warning("Blocked update from non-whitelisted user %s", user.id)
            return None

        return await handler(event, data)
