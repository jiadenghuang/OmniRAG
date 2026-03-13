from omnirag.agent import OmniRAGAgent

def main():
    """Main entry point for OmniRAG Demonstration."""
    agent = OmniRAGAgent()
    
    queries = [
        "What is OPPO Research doing in AI?",
        "Explain Agentic AI.",
        "How does RAG work?"
    ]

    for q in queries:
        agent.run(q)

if __name__ == "__main__":
    main()
