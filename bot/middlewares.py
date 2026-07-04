from typing import Awaitable, Callable, Dict, Any

from aiogram import BaseMiddleware
from aiogram.types import Message

from bot.storage.history_repo import HistoryRepository
from bot.config import config
from bot.logger.run_logger import logger


class RestrictionMiddleware(BaseMiddleware):
    def __init__(self, history_repo: HistoryRepository):
        self.history_repo = history_repo
        super().__init__()

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        if event.chat.type != 'private':
            return
        
        user_id = event.from_user.id

        rpm = await self.history_repo.get_message_count(user_id, minutes_delta=1)
        if rpm > config.MAX_MESSAGES_PER_MINUTE:
            logger.warning(f'Requests Per Minute exceeded: {rpm}')
            return await event.answer('Слишком много сообщений в минуту... Мозг гниёт...')
        
        rpd = await self.history_repo.get_message_count(user_id, days_delta=1)
        if rpd > config.MAX_MESSAGES_PER_DAY:
            logger.warning(f'Requests Per Day exceeded: {rpd}')
            return await event.answer('На сегодня хватит, я устал, давай завтра')
        
        return await handler(event, data)
