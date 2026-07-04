from bot.storage.history_repo import HistoryRepository
from bot.services.llm_client import LLMClient
from bot.config import load_system_prompt, config


class ChatService:
    def __init__(self, history_repo: HistoryRepository, llm_client: LLMClient):
        self.history_repo = history_repo
        self.llm_client = llm_client

    async def handle_user_request(self, user_id: int, text: str) -> str:
        await self.history_repo.save_message(user_id, 'user', text)
        history = await self.history_repo.get_recent_messages(user_id, config.HISTORY_MESSAGES_LIMIT)
        messages = [{'role': 'system', 'content': load_system_prompt()}] + history
        response_text = await self.llm_client.generate_response(messages)
        await self.history_repo.save_message(user_id, 'assistant', response_text)
        return response_text
    
    async def reset_chat(self, user_id: int) -> None:
        await self.history_repo.clear_history(user_id)
