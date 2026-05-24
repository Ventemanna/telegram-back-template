import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from app.config import settings
from app.database.session import async_session_factory
from app.handlers import start
from app.logging_setup import setup_logging
from app.middlewares.whitelist import WhitelistMiddleware
from app.scheduler.setup import setup_scheduler

logger = logging.getLogger(__name__)


async def main() -> None:
    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    setup_logging(bot, settings.ALERT_CHAT_ID, level=settings.LOG_LEVEL)

    dp = Dispatcher()
    dp.update.middleware(WhitelistMiddleware())

    dp.include_router(start.router)
    # dp.include_router(other.router)

    scheduler = setup_scheduler(async_session_factory)
    scheduler.start()
    logger.info("Scheduler started")

    try:
        logger.info("Bot is starting...")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        scheduler.shutdown(wait=False)
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
