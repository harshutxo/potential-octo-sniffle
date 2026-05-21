from src.memomate.chat import ChatService
from src.memomate.memory import MemoryStore


def test_chat_remembers_facts(tmp_path):
    service = ChatService(MemoryStore(str(tmp_path / "memory.sqlite3")))
    assert "Got it" in service.respond("u1", "remember my timezone is IST")
    reply = service.respond("u1", "what do you know about me?")
    assert "timezone is IST" in reply

