import asyncio
from openrouter import OpenRouter

from bot.config import config
from bot.logger.run_logger import logger


class LLMClient:
    def __init__(self):
        self._api_key = config.LLM_API_KEY
        self._name = config.LLM_NAME
    
    async def generate_response(self, messages) -> str:
        if not self._api_key:
            logger.error('Error: LLM API is wrong')
            return "Ошибка: API ключ ИИ-модели не задан"
        try:
            async with OpenRouter(api_key=self._api_key) as client:
                response = await client.chat.send_async(
                    model=self._name,
                    messages=messages
                )
            return response.choices[0].message.content
        except Exception as e: # TODO
            logger.exception(f'Unhandled exception: {e}')
            return f'Ошибка: {e}'
