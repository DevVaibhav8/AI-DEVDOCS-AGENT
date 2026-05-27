# AI-DEVDOCS-AGENT

A beginner-to-intermediate Agentic AI project built using Python, LangChain, Groq LLM, FAISS, and HuggingFace embeddings.

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Embeddings
- Chunking
- Vector Databases
- Semantic Search
- LLM Tool Routing
- Multi-tool AI Agent Architecture
- Conversational Memory
- CLI-based AI Assistant

---

# Features

## Semantic Document Search
- Uses embeddings + FAISS for semantic retrieval
- Retrieves relevant chunks based on user queries

## Agentic AI Routing
- LLM dynamically selects tools
- Multi-tool architecture

## Conversational Memory
- Maintains previous chat history
- Enables contextual conversations

## RAG Pipeline
- Retrieves relevant document chunks
- Injects context into LLM prompts
- Generates grounded responses

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| LangChain | AI orchestration |
| Groq API | LLM inference |
| Llama 3.1 | Language model |
| FAISS | Vector database |
| HuggingFace Embeddings | Text embeddings |
| dotenv | Environment variables |

---

# Project Architecture

```text
User Query
↓
Conversation Memory
↓
LLM Router
↓
Tool Selection
↓
Retriever
↓
FAISS Similarity Search
↓
Context Retrieval
↓
LLM Response Generation
↓
Memory Update
```

---

# Folder Structure

```text
ai-devdocs-agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── data/
│   └── docs.txt
│
├── src/
│   ├── agent.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── loader.py
│   ├── memory.py
│   ├── retriever.py
│   ├── tools.py
│   ├── tool_registry.py
│   └── vector_store.py
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_url>
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Add Groq API Key

Create `.env`

```env
GROQ_API_KEY=your_api_key
```

---

## 5. Run Application

```bash
python app.py
```

---

# Example Questions

- What is FAISS?
- What are embeddings?
- Summarize the document
- What awards did Akshay Kumar win?

---

# What I Learned

This project helped me understand:

- RAG architecture
- Embeddings and vector search
- Chunking strategies
- Agentic AI workflows
- Tool orchestration
- LLM routing
- Conversational memory
- Modular AI engineering architecture

---

# Future Improvements

- Web search tool
- MCP-style architecture
- Multi-step reasoning
- Streamlit frontend
- LangGraph integration
- Persistent vector database
- Semantic chunking