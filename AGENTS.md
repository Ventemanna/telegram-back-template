# Project: Telegram Bot

## Overview

An internal Telegram bot for team use, built with **aiogram 3.x** and **Python 3.12**.

Key capabilities:
- Whitelist access control (synced from external API to Postgres every hour)
- OpenRouter LLM integration (via API key)
- External REST API calls (async httpx)
- Browser automation via Playwright
- Scheduled background jobs (APScheduler)
- Error forwarding to a designated Telegram chat

## Stack

| Layer | Technology |
|---|---|
| Bot framework | aiogram 3.x |
| Language | Python 3.12 |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.x (async) + asyncpg |
| Migrations | Alembic |
| Config | pydantic-settings + `.env` |
| HTTP client | httpx (async) |
| Browser | Playwright (async, Chromium) |
| LLM | OpenRouter API |
| Scheduler | APScheduler 3.x (AsyncIOScheduler) |
| Infrastructure | Docker Compose |

## Project Structure

```
app/
├── main.py               # Entry point
├── config.py             # Settings via pydantic-settings
├── logging_setup.py      # Standard logging + Telegram error forwarding
├── handlers/             # aiogram routers — receive commands, call services
├── middlewares/          # Whitelist check on every update
├── services/             # Business logic + external integrations
│   ├── api_client.py     # Base async HTTP client
│   ├── openrouter.py     # OpenRouter LLM client
│   └── playwright_service.py
├── repositories/         # DB queries only, no business logic
│   ├── whitelist_repo.py
│   └── user_repo.py
├── models/               # SQLAlchemy ORM models
├── scheduler/            # APScheduler setup + jobs
│   └── jobs/
│       └── sync_whitelist.py  # Runs every hour
└── database/             # Engine, session factory, Base
migrations/               # Alembic migration files
```

## Whitelist Flow

```
[Scheduler — every hour]
  → sync_whitelist.run()
      → GET WHITELIST_API_URL
      → whitelist_repo.bulk_sync(telegram_ids)  → DB

[Incoming Telegram update]
  → WhitelistMiddleware
      → whitelist_repo.is_allowed(telegram_id)  → DB
      → reject silently if not allowed
```

## Error Logging Flow

Any `logging.error(...)` or `logging.exception(...)` call is forwarded to `ALERT_CHAT_ID` via `TelegramLogHandler` in `logging_setup.py`.

## Conventions

- **All async** — use `async/await` throughout
- **Handlers → Services → Repositories** — never skip layers
- **No hardcoded secrets** — use `app/config.py` (pydantic-settings) for everything
- **English** in code, comments, and documentation
- **Russian** in dialogue with the AI agent

## Environment Variables

See `.env.example` for the full list. Required:
- `BOT_TOKEN` — Telegram bot token
- `DATABASE_URL` — `postgresql+asyncpg://...`
- `OPENROUTER_API_KEY`
- `WHITELIST_API_URL`
- `ALERT_CHAT_ID`

## Running

```bash
# Start database
docker compose up -d db

# Apply migrations
alembic upgrade head

# Run bot locally
python -m app.main

# Run everything in Docker
docker compose up --build
```

## Adding a New Scheduled Job

1. Create `app/scheduler/jobs/my_job.py` with an `async def run(...)` function
2. Register it in `app/scheduler/setup.py`:
   ```python
   scheduler.add_job(my_job.run, trigger="cron", hour=9, minute=0, ...)
   ```

## Adding a New Handler

1. Create `app/handlers/my_handler.py` with a `router = Router()`
2. Include it in `app/main.py`:
   ```python
   dp.include_router(my_handler.router)
   ```
