# Agent Prompt: Scheduler & Background Jobs

You are working on the APScheduler background jobs layer.

## Key files
- `app/scheduler/setup.py` — creates `AsyncIOScheduler` and registers all jobs
- `app/scheduler/jobs/` — one file per job, each has `async def run(...):`

## Adding a new job

1. Create `app/scheduler/jobs/my_job.py`:
```python
import logging
from sqlalchemy.ext.asyncio import async_sessionmaker

logger = logging.getLogger(__name__)

async def run(session_factory: async_sessionmaker) -> None:
    logger.info("Running my_job...")
    try:
        async with session_factory() as session:
            pass  # your logic here
    except Exception:
        logger.error("my_job failed", exc_info=True)
```

2. Register in `app/scheduler/setup.py`:
```python
from app.scheduler.jobs import my_job

# Cron: every day at 09:00
scheduler.add_job(my_job.run, trigger="cron", hour=9, minute=0, args=[session_factory])

# Interval: every 30 minutes
scheduler.add_job(my_job.run, trigger="interval", minutes=30, args=[session_factory])
```

## Rules
- Always wrap job body in try/except and call `logger.error(..., exc_info=True)` on failure
  (this triggers TelegramLogHandler and sends the error to ALERT_CHAT_ID)
- Jobs run in the same event loop as the bot — keep them non-blocking (async)
- If the job needs the bot instance (e.g. to send messages), pass `bot` as an arg
