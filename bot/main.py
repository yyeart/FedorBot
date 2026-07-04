import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import config
from bot.services.chat_service import ChatService
from bot.services.llm_client import LLMClient
from bot.storage.db import init_db
from bot.storage.history_repo import HistoryRepository
from bot.handlers import router
from bot.middlewares import RestrictionMiddleware
from bot.logger.run_logger import logger


async def main() -> None:
    init_db()
    
    history_repo = HistoryRepository()
    llm_client = LLMClient()
    chat_service = ChatService(history_repo=history_repo, llm_client=llm_client)

    dp = Dispatcher()
    dp.message.middleware(RestrictionMiddleware(history_repo=history_repo))
    dp.include_router(router)
    dp['chat_service'] = chat_service

    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    await bot.delete_webhook(drop_pending_updates=True)
    logger.info('[BOT] Deleted webhook')

    await dp.start_polling(bot)
    logger.info('[DP] Started polling')

if __name__ == '__main__':
    asyncio.run(main())
