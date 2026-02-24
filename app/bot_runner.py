from aiogram import Bot, Dispatcher

from app.bot.handlers import router
from app.core.config import get_settings


async def start_bot() -> None:
    settings = get_settings()

    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)
