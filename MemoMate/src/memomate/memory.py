import sqlite3
from pathlib import Path


class MemoryStore:
    def __init__(self, db_path: str = "memomate.sqlite3") -> None:
        self.db_path = Path(db_path)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    kind TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def remember(self, user_id: str, kind: str, content: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO memories (user_id, kind, content) VALUES (?, ?, ?)",
                (user_id, kind, content),
            )

    def recall(self, user_id: str, limit: int = 5) -> list[str]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT content FROM memories
                WHERE user_id = ?
                ORDER BY created_at DESC, id DESC
                LIMIT ?
                """,
                (user_id, limit),
            ).fetchall()
        return [row[0] for row in rows]

