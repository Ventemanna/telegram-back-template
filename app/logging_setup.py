import asyncio
import html
import logging

from aiogram import Bot


class TelegramLogHandler(logging.Handler):
    """Forwards ERROR and above to ALERT_CHAT_ID in Telegram."""

    def __init__(self, bot: Bot, chat_id: int) -> None:
        super().__init__(level=logging.ERROR)
        self.bot = bot
        self.chat_id = chat_id

    def emit(self, record: logging.LogRecord) -> None:
        text = html.escape(self.format(record))
        # Telegram message limit is 4096 chars
        max_len = 4096 - 50  # reserve space for tags
        if len(text) > max_len:
            text = text[:max_len] + "\n... (truncated)"
        msg = f"<b>{record.levelname}</b>\n<code>{text}</code>"
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                asyncio.create_task(self.bot.send_message(self.chat_id, msg, parse_mode="HTML"))
        except Exception:
            self.handleError(record)


def setup_logging(bot: Bot, chat_id: int, level: str = "INFO") -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    telegram_handler = TelegramLogHandler(bot, chat_id)
    logging.getLogger().addHandler(telegram_handler)
