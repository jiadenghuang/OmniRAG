import os
from typing import List, Dict

class VectorDBMock:
    """Mock Vector Database for RAG demonstration."""
    def __init__(self):
        self.data = [
            {"text": "OPPO Research Institute focuses on frontier AI research.", "source": "Internal Doc"},
            {"text": "Agentic AI refers to AI that can autonomously perform tasks using tools.", "source": "Whitepaper"},
            {"text": "RAG (Retrieval-Augmented Generation) combines retrieval with generative models.", "source": "Tech Blog"},
            {"text": "Self-reflection in agents improves accuracy by verifying their own outputs.", "source": "Research Paper"}
        ]

    def similarity_search(self, query: str, top_k: int = 2) -> List[Dict]:
        """Simple keyword-based mock search."""
        results = [doc for doc in self.data if any(word.lower() in doc['text'].lower() for word in query.split())]
        return results[:top_k]

class RAGPipeline:
    def __init__(self):
        self.db = VectorDBMock()

    def retrieve(self, query: str) -> str:
        results = self.db.similarity_search(query)
        if not results:
            return "No relevant context found."
        context = "\n".join([f"[{res['source']}] {res['text']}" for res in results])
        return context
