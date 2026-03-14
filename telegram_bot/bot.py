from __future__ import annotations

import asyncio

from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from shared.config import get_settings


settings = get_settings()
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer("Hello from the Telegram bot!")


@router.message(F.text == "/ping")
async def ping(message: Message) -> None:
    await message.answer("Pong from Telegram bot!")


async def main() -> None:
    if not settings.telegram_token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set in the environment.")

    bot = Bot(token=settings.telegram_token)
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

