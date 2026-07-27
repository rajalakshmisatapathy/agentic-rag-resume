# 📄 Agentic RAG Resume Q&A

An end-to-end **Agentic RAG** application that lets you upload a candidate's resume and ask natural language questions about them. Built with LangGraph, ChromaDB, Groq, and React.

---

## 🧠 What Makes This Agentic?

Unlike a traditional RAG pipeline that blindly retrieves and answers, this system:

- **Plans** before retrieving — rewrites queries for better search
- **Selects tools** based on the question type
- **Reflects** on answers — validates grounding before returning
- **Handles multi-hop questions** — chains tools when needed

---

## 🏗️ Architecture

```
User Question
      ↓
LangGraph Agent (Planner + Executor)
      ↓
Tool Selection
  ├── ResumeRetrieverTool
  ├── CandidateSummaryTool
  ├── SkillMatchingTool
  └── ExperienceCalculatorTool
      ↓
ChromaDB (Vector Search)
      ↓
Groq LLM (Answer Generation)
      ↓
Reflection Loop (Answer Validation)
      ↓
Final Answer
```

---

## 🗂️ Project Structure

```
agentic-rag-resume/
├── data/
│   ├── raw/                    # Uploaded PDF resumes
│   └── processed/              # Cleaned text
├── src/
│   ├── ingestion/              # PDF parsing, cleaning, chunking
│   ├── embeddings/             # Embedding with nomic-embed-text
│   ├── vectorstore/            # ChromaDB storage and retrieval
│   ├── retrieval/              # RAG pipeline + query rewriting
│   ├── agents/                 # LangGraph agent + reflection
│   ├── tools/                  # Agent tools
│   ├── evaluation/             # Eval dataset + metrics
│   └── api/                    # FastAPI backend
├── frontend-react/             # React frontend
├── .env.example                # Environment variables template
└── requirements.txt
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Agent Framework | LangGraph |
| LLM | Groq (Llama 3.1 8B / 70B) |
| Embeddings | Ollama (nomic-embed-text) |
| Vector Database | ChromaDB |
| PDF Parsing | PyMuPDF |
| Backend API | FastAPI |
| Frontend | React |
| Observability | LangSmith |

---

## 🚀 Getting Started

## 🔌 Ollama Configuration

Ollama is used for generating embeddings locally. You have two options:

### Option A: Ollama inside Docker (default)
The `docker-compose.yml` includes an Ollama container. After starting, pull the model:
```bash
docker exec ollama ollama pull nomic-embed-text
```

### Option B: Use your local Ollama instance (recommended for development)
If you already have Ollama running locally, skip the Ollama container and point the backend to your host machine instead.

Update `OLLAMA_HOST` in your `.env`:

### Prerequisites

- Python 3.13+
- Node.js 18+
- Ollama installed and running
- Groq API key (free at [console.groq.com](https://console.groq.com))

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/agentic-rag-resume.git
cd agentic-rag-resume
```

### 2. Set up Python environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

### 3. Set up environment variables

```bash
cp .env.example .env
```

Fill in your API keys in `.env`.

### 4. Pull the embedding model

```bash
ollama pull nomic-embed-text
```

### 5. Notes
- `chroma_db/` is created automatically on first run — no setup needed
- `data/raw/` is created automatically on startup
- Never commit your `.env` file — it is already in `.gitignore`

### 5. Start the backend

```bash
uvicorn src.api.main:app --reload
```

### 6. Start the frontend

```bash
cd frontend-react
npm install
npm start
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

---

## 💬 How to Use

1. **Upload** a PDF resume on the upload page
2. **Click** Upload & Continue
3. **Ask** any question about the candidate in the chat

### Example Questions

- `What programming languages does the candidate know?`
- `How many years of experience does the candidate have?`
- `Does the candidate have microservices experience?`
- `What is the candidate's educational background?`
- `Does the candidate know Kubernetes?`

---

## 🔬 Phases Built

| Phase | Description |
|---|---|
| Phase 1 | Project setup and architecture |
| Phase 2 | PDF parsing, cleaning, chunking |
| Phase 3 | Embeddings with nomic-embed-text |
| Phase 4 | ChromaDB vector storage and retrieval |
| Phase 5 | Basic RAG pipeline |
| Phase 6 | LangGraph agent with tools |
| Phase 7 | Query rewriting and reflection loop |
| Phase 8 | Custom evaluation pipeline |
| Phase 9 | FastAPI backend + React frontend |

---

## 📊 Evaluation Results

| Metric | Score |
|---|---|
| Grounded answers | 4/5 (80%) |
| Avg confidence | 1.0 |
| Avg term precision | 0.79 |

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Groq API key |
| `GOOGLE_API_KEY` | Google AI Studio key (optional) |
| `LANGCHAIN_API_KEY` | LangSmith key (optional) |
| `LANGCHAIN_TRACING_V2` | Enable LangSmith tracing |
| `LLM_MODEL` | LLM model name |

---

## 🛣️ Roadmap

- [ ] Multi-candidate comparison
- [ ] Support for DOCX resumes
- [ ] Candidate ranking by job description
- [ ] Fine-tuned embedding model for resumes
- [ ] Docker deployment

---

## 👩‍💻 Author

**Rajalakshmi Satapathy**  
Senior Backend & AI Engineer  
[LinkedIn](https://www.linkedin.com/in/rajalakshmi-satapathy-014752151) · [GitHub](https://github.com/rajalakshmisatapathy)
