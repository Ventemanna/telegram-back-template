# Telegram Bot

Internal Telegram bot for team use. Built with aiogram 3.x and Python 3.12.

## Features

- Whitelist access control — only allowed users can interact with the bot
- OpenRouter LLM integration
- External REST API calls (async httpx)
- Browser automation via Playwright
- Scheduled background jobs (APScheduler)
- Error forwarding to a Telegram chat

## Stack

| Layer | Technology |
|---|---|
| Bot | aiogram 3.x |
| Language | Python 3.12 |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.x (async) + asyncpg |
| Migrations | Alembic |
| Config | pydantic-settings + `.env` |
| HTTP client | httpx (async) |
| Browser | Playwright (Chromium) |
| LLM | OpenRouter API |
| Scheduler | APScheduler 3.x |
| Infrastructure | Docker Compose |

## Project Structure

```
app/
├── main.py               # Entry point
├── config.py             # Settings (pydantic-settings)
├── logging_setup.py      # Logging + Telegram error forwarding
├── handlers/             # aiogram routers
├── middlewares/          # Whitelist middleware
├── services/             # Business logic + integrations
│   ├── api_client.py     # Base async HTTP client
│   ├── openrouter.py     # OpenRouter LLM
│   └── playwright_service.py
├── repositories/         # DB queries
├── models/               # SQLAlchemy ORM models
├── scheduler/            # APScheduler jobs
└── database/             # Session factory, Base
migrations/               # Alembic migration files
```

## Setup

### 1. Clone and create virtual environment

```bash
git clone <repo-url>
cd <repo-name>
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2. Configure environment

```bash
cp .env.example .env
```

Fill in `.env`:

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Telegram bot token from @BotFather |
| `DATABASE_URL` | `postgresql+asyncpg://user:password@localhost:5432/dbname` |
| `OPENROUTER_API_KEY` | OpenRouter API key |
| `WHITELIST_API_URL` | URL of the external whitelist API |
| `ALERT_CHAT_ID` | Telegram chat ID for error notifications |
| `POSTGRES_USER` | Postgres username (for Docker Compose) |
| `POSTGRES_PASSWORD` | Postgres password (for Docker Compose) |
| `POSTGRES_DB` | Postgres database name (for Docker Compose) |

### 3. Start the database

```bash
docker compose up -d db
```

### 4. Apply migrations

```bash
alembic upgrade head
```

### 5. Add yourself to the whitelist

```bash
# Replace 123456789 with your Telegram ID (get it from @userinfobot)
psql -U user -d dbname -c "INSERT INTO whitelist_users (telegram_id) VALUES (123456789);"
```

### 6. Run the bot

```bash
python -m app.main
```

## Adding a New Command

1. Create `app/handlers/my_handler.py`:

```python
from aiogram import Router
from aiogram.types import Message

router = Router()

@router.message(...)
async def my_command(message: Message) -> None:
    await message.answer("Hello!")
```

2. Register in `app/main.py`:

```python
from app.handlers import my_handler
dp.include_router(my_handler.router)
```

## Adding a New Scheduled Job

1. Create `app/scheduler/jobs/my_job.py`:

```python
import logging

logger = logging.getLogger(__name__)

async def run(session_factory) -> None:
    try:
        pass  # your logic here
    except Exception:
        logger.error("my_job failed", exc_info=True)
```

2. Register in `app/scheduler/setup.py`:

```python
from app.scheduler.jobs import my_job
scheduler.add_job(my_job.run, trigger="cron", hour=9, minute=0, args=[session_factory])
```

## Docker (full stack)

```bash
docker compose up --build
```
