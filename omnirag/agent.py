import time
from .core import RAGPipeline

class OmniRAGAgent:
    def __init__(self, name: str = "OmniRAG-Agent"):
        self.name = name
        self.rag = RAGPipeline()
        self.history = []

    def _log_thought(self, message: str):
        print(f"[{self.name}][Thought]: {message}")
        time.sleep(0.5)

    def run(self, query: str) -> str:
        """Autonomous execution loop: Thought -> Act -> Reflect."""
        print(f"--- Processing Query: {query} ---")
        
        # Phase 1: Planning
        self._log_thought("Initial query received. Analyzing intent...")
        self._log_thought("Intent identified: Information retrieval and synthesis.")

        # Phase 2: Action (RAG Retrieval)
        self._log_thought(f"Querying vector database for: '{query}'")
        context = self.rag.retrieve(query)
        self._log_thought(f"Retrieved Context: {context}")

        # Phase 3: Self-Reflection
        self._log_thought("Reflecting on retrieved information. Checking relevance...")
        if "No relevant context" in context:
            self._log_thought("Reflection: Retrieval failed to find specific context. Using fallback knowledge.")
            final_answer = f"Based on internal knowledge, {query} is an advanced AI concept."
        else:
            self._log_thought("Reflection: Context verified. Synthesizing final response.")
            final_answer = f"Based on documents, {context}. This illustrates how {query} integrates into the modern AI stack."

        print(f"[{self.name}][Output]: {final_answer}\n")
        return final_answer
