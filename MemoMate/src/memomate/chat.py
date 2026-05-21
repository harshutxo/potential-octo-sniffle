from .memory import MemoryStore


class ChatService:
    def __init__(self, memory: MemoryStore) -> None:
        self.memory = memory

    def respond(self, user_id: str, message: str) -> str:
        if message.lower().startswith("remember "):
            fact = message.removeprefix("remember ").strip()
            self.memory.remember(user_id, "fact", fact)
            return "Got it. I will keep that in memory."

        memories = self.memory.recall(user_id)
        memory_text = "; ".join(memories) if memories else "no saved memories"
        self.memory.remember(user_id, "turn", f"User said: {message}")
        return f"Using {memory_text}, here is a helpful reply to: {message}"

