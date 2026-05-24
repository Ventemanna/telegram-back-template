# Agent Prompt: Bot Logic

You are working on the aiogram Telegram bot layer.

## Key files
- `app/main.py` — bot and dispatcher setup, middleware registration, scheduler start
- `app/handlers/` — one file per command group, each exports a `router = Router()`
- `app/middlewares/whitelist.py` — runs before every handler, checks DB whitelist

## Patterns
- Register routers with `dp.include_router(...)` in `main.py`
- Use `@router.message(CommandStart())` style filters
- Handlers should be thin: parse input, call a service, send response
- Avoid DB calls directly in handlers — use a service or repository

## Middleware
- `WhitelistMiddleware` is registered on `dp.update` (all update types)
- Non-whitelisted users are silently dropped (return None)
