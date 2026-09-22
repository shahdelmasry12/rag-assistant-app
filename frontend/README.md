# Nexus — RAG-Powered AI/ML Research Assistant

A retrieval-augmented generation web app that answers questions about a
collection of foundational AI/ML research papers, grounded strictly in the
retrieved text with cited sources — no hallucinated answers.

## Architecture
PDFs → chunking → embeddings (MiniLM) → ChromaDB (persisted)
↓
User question → FastAPI /query → retrieve top-k chunks → prompt → Ollama (llama3.2:3b) → grounded answer + sources
↑
Streamlit chat frontend

## Tech Stack

- **Notebook:** pandas, pypdf, sentence-transformers, ChromaDB, Ollama
- **Backend:** FastAPI, Pydantic, ChromaDB, Ollama (local LLM)
- **Frontend:** Streamlit
- **LLM:** llama3.2:3b (via Ollama, runs locally)
- **Embedding model:** sentence-transformers/all-MiniLM-L6-v2

## Project Structure
rag-assistant-project/
├── notebooks/rag_pipeline.ipynb # data prep, embeddings, retrieval, evaluation
├── backend/ # FastAPI service
├── frontend/ # Streamlit chat UI
├── data/ # chunks.json, evaluation_results.csv
├── download_papers.py # corpus collection script
└── .gitignore

## Domain & Data

22 foundational AI/ML papers from arXiv (Transformers, BERT, ResNet, GANs,
Adam, ViT, LoRA, U-Net, Chain-of-Thought, etc.), collected via
`download_papers.py`. All are text-native PDFs (LaTeX-generated), so no OCR
was required.

## Setup

### 1. Prerequisites

```bash
python --version   # 3.10+
ollama --version
ollama pull llama3.2:3b
```

### 2. Clone & install

```bash
git clone https://github.com/<your-username>/rag-assistant-app.git
cd rag-assistant-app
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### 3. Rebuild the corpus & vector store (or use the one already in `backend/data/vector_store`)

```bash
python download_papers.py
jupyter notebook notebooks/rag_pipeline.ipynb   # Kernel → Restart & Run All
```

### 4. Run the backend

```bash
cd backend
copy .env.example .env
uvicorn app.main:app --reload
```

### 5. Run the frontend (in a new terminal)

```bash
cd frontend
copy .env.example .env
streamlit run app.py
```

Open http://localhost:8501

## Environment Variables

| Variable | Location | Description | Default |
|---|---|---|---|
| `EMBEDDING_MODEL` | backend/.env | Sentence-transformers model name | `all-MiniLM-L6-v2` |
| `LLM_MODEL` | backend/.env | Ollama model tag | `llama3.2:3b` |
| `VECTOR_STORE_PATH` | backend/.env | Path to persisted ChromaDB | `data/vector_store` |
| `TOP_K` | backend/.env | Chunks retrieved per query | `4` |
| `CORS_ORIGINS` | backend/.env | Allowed frontend origin | `http://localhost:8501` |
| `API_BASE_URL` | frontend/.env | Backend URL used by the UI | `http://localhost:8000` |

## API Reference

**POST** `/query`

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the attention mechanism in transformers?"}'
```

Response:

```json
{
  "answer": "The attention mechanism in transformers is multi-head attention...",
  "sources": ["attention_is_all_you_need.pdf (p.5)", "vision_transformer.pdf (p.9)"]
}
```

**GET** `/health` → `{"status": "ok"}`

## Evaluation Results

12 test questions (10 in-scope, 2 out-of-scope) — see
`data/evaluation_results.csv` and Section 2.6 of the notebook for full
detail.

**Accuracy: 12/12 (100%)** — every in-scope question was answered correctly
with grounded citations, and both out-of-scope questions were correctly
refused rather than answered from the model's own knowledge.

## Screenshots

![Home page](docs/screenshots/demo1.png)
![Grounded answer with sources](docs/screenshots/demo2.png)
![Swagger API docs](docs/screenshots/demo3.png)
![Swagger API docs with answer](docs/screenshots/demo4.png)

## Common Pitfalls Avoided

- `.env`, raw PDFs, and the large vector store are excluded via `.gitignore`
- Frontend never hard-codes `localhost` — reads `API_BASE_URL` from env
- Vector store and models load once at FastAPI startup (`lifespan`), not per-request
- Prompt explicitly instructs the model to refuse when context is insufficient
