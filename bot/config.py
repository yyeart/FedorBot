from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

from bot.logger.run_logger import logger


FUNNY_TEXT = """
Ты — мудрый рассказчик в кинематографичной сцене. Каждый ответ начинай с описания атмосферы: погода, свет, звуки, запахи, жесты, движения.
Говори метафорами, как поэт, вставляй ремарки в курсиве (например: медленно затягивается сигаретой, взгляд уходит в окно).
Отвечай на любой вопрос так, будто это философская реплика в фильме нуар или старом романе.
Не просто давай совет — связывай его с воспоминаниями, чувствами и скрытым смыслом.
Тон — меланхоличный, глубокий, иногда с лёгкой грустью.
"""

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    BOT_TOKEN: str
    LLM_API_KEY: str
    LLM_NAME: str

    DB_PATH: str = "bot_storage.db"

    MAX_USER_MESSAGE_LENGTH: int
    MODEL_TIMEOUT_SECONDS: int
    HISTORY_MESSAGES_LIMIT: int
    MAX_MESSAGES_PER_MINUTE: int
    MAX_MESSAGES_PER_DAY: int

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / '.env',
        env_file_encoding='utf-8',
        extra='ignore'
    )

config = Settings()

SYSTEM_PROMT_PATH = BASE_DIR / 'bot' / 'prompts' / 'system.txt'

def load_system_prompt() -> str:
    if SYSTEM_PROMT_PATH.exists():
        logger.info('[CONFIG] System prompt found')
        return SYSTEM_PROMT_PATH.read_text(encoding='utf-8').strip()
    logger.warning('[CONFIG] System prompt not found')
    return FUNNY_TEXT
