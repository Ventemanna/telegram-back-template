# Project Context

Internal Telegram bot for a team. Python 3.12, aiogram 3.x, async throughout.

**Access control:** Whitelist is stored in Postgres (`whitelist_users` table). Synced every hour from an external API by an APScheduler job. The aiogram middleware checks the DB on every incoming update — no direct API calls in middleware.

**LLM:** OpenRouter API. Client is in `app/services/openrouter.py`. Inherits `BaseAPIClient` from `app/services/api_client.py`.

**Browser automation:** Playwright (async, headless Chromium). Helper in `app/services/playwright_service.py`.

**Error visibility:** `logging.error()` and above are forwarded to a Telegram chat (`ALERT_CHAT_ID`) via `TelegramLogHandler` in `app/logging_setup.py`.

**Layer rules:**
- Handlers call Services or Repositories (prefer Services for any logic)
- Services call Repositories and external APIs
- Repositories only do DB queries
