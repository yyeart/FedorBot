import sqlite3
from bot.config import config


class HistoryRepository:
    def __init__(self):
        self.db_path = config.DB_PATH

    async def save_message(self, user_id: int, role: str, content: str) -> None:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO messages (user_id, role, content) VALUES (?, ?, ?)",
                (user_id, role, content)
            )
            conn.commit()

    async def get_recent_messages(self, user_id: int, limit: int) -> list[dict[str, str]]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT role, content FROM (
                    SELECT role, content, id FROM messages 
                    WHERE user_id = ? 
                    ORDER BY id DESC 
                    LIMIT ?
                ) ORDER BY id ASC
                """, (user_id, limit)
            )
            return [{'role': row[0], 'content': row[1]} for row in cursor.fetchall()]
        
    async def get_message_count(self, user_id: int, minutes_delta: int = None, days_delta: int = None) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            if minutes_delta:
                time_filter = f'-{minutes_delta} minutes'
            elif days_delta:
                time_filter = f'-{days_delta} days'
            else:
                return 0
            cursor.execute(
                "SELECT COUNT(*) FROM messages WHERE user_id = ? AND role = 'user' "
                f"AND created_at >= datetime('now', ?)", (user_id, time_filter)
            )
            return cursor.fetchone()[0]
    
    async def clear_history(self, user_id: int) -> None:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM messages WHERE user_id = ?", (user_id,)
            )
            conn.commit()
    