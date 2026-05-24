from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.ext.asyncio import async_sessionmaker

from app.scheduler.jobs import sync_whitelist


def setup_scheduler(session_factory: async_sessionmaker) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()

    # Sync whitelist every hour
    scheduler.add_job(
        sync_whitelist.run,
        trigger="interval",
        hours=1,
        args=[session_factory],
        id="sync_whitelist",
        replace_existing=True,
    )

    # Add more scheduled jobs here:
    # scheduler.add_job(some_job.run, trigger="cron", hour=9, minute=0, ...)

    return scheduler
