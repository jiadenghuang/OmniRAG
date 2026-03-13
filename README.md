# 🚀 OmniRAG: Autonomous Agentic RAG Framework

**OmniRAG** is a next-generation retrieval framework designed to bridge the gap between static information retrieval and dynamic, agentic exploration. This project showcases a self-reflective reasoning cycle that allows autonomous agents to verify, reason, and adapt based on retrieved context.

---

## 🏗️ Core Architecture
OmniRAG is built on a modular, intent-driven architecture:
1.  **Autonomous Execution Loop**: Implements a `Thought -> Act -> Reflect` cycle for information synthesis.
2.  **Self-Reflective Reasoning**: Agents dynamically assess the quality of retrieved data before generating a response.
3.  **Modular Retrieval Engine**: A plug-and-play RAG pipeline that can be extended to various vector databases.

## 🚀 Key Features
- **Intent Analysis**: Deeply understands user queries before initiating retrieval.
- **Dynamic Context Verification**: Prevents hallucinations by validating data relevance in real-time.
- **Zero-Latency Mock Vector DB**: Integrated demonstration database for rapid local testing.

---

## 🛠️ Getting Started

### 📋 Prerequisites
- Python 3.9+
- pip

### 🔧 Installation
```bash
git clone https://github.com/jiadenghuang/OmniRAG.git
cd OmniRAG
pip install -r requirements.txt
```

### 🏃 Quick Start
Run the demonstration script:
```bash
python main.py
```

---

## 🧪 Future Roadmap
- [ ] **Multi-Agent Orchestration**: Introducing specialized agents for different knowledge domains.
- [ ] **Long-Term Memory**: Persistent vector storage across multiple sessions.
- [ ] **Advanced Prompt Security**: Integration of **PoU (Proof-of-Use)** protocols for tool-call security.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

---

### 🎓 Developed by Jiadeng Huang
Researcher @ **OPPO Research Institute**. Focused on LLMs, Agentic AI, and RAG.
- **LinkedIn**: [jiadeng-huang](https://www.linkedin.com/in/jiadeng-huang-042398147/)
- **Google Scholar**: [Jiadeng Huang](https://scholar.google.com/citations?user=Jiadeng+Huang)
