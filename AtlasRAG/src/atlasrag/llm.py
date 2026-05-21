from .schemas import Citation


class LLMClient:
    def answer(self, question: str, citations: list[Citation]) -> str:
        raise NotImplementedError


class MockLLMClient(LLMClient):
    def answer(self, question: str, citations: list[Citation]) -> str:
        if not citations:
            return "I do not have enough indexed context to answer that yet."
        evidence = " ".join(c.snippet for c in citations[:2])
        return (
            f"Based on the indexed knowledge base, the answer to '{question}' is: "
            f"{evidence[:450]}"
        )

