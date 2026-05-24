from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.whitelist import WhitelistUser


class WhitelistRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def is_allowed(self, telegram_id: int) -> bool:
        result = await self.session.execute(
            select(WhitelistUser.id).where(WhitelistUser.telegram_id == telegram_id)
        )
        return result.scalar_one_or_none() is not None

    async def bulk_sync(self, telegram_ids: list[int]) -> None:
        """Replace the entire whitelist with a fresh list from the API."""
        await self.session.execute(delete(WhitelistUser))
        for tg_id in telegram_ids:
            self.session.add(WhitelistUser(telegram_id=tg_id))
        await self.session.commit()
