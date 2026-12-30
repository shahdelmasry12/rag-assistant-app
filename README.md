
## 📚 Domain & Data

**22 foundational AI/ML research papers** collected from arXiv, spanning core architectures and techniques:

> Attention Is All You Need · BERT · ResNet · GANs · Adam · Batch Normalization · Word2Vec · YOLOv1 · Vision Transformer · LoRA · RAG · GPT-3 · U-Net · Seq2Seq · VAE · CLIP · DistilBERT · Sentence-BERT · Chain-of-Thought · Dense Passage Retrieval · XGBoost · LLaMA 2

All papers are LaTeX-generated PDFs, so text extraction is clean with **no OCR required** — verified manually before processing.

## 🚀 Setup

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
.venv\\Scripts\\activate
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### 3. Rebuild the corpus & vector store

*(or skip this — the persisted vector store already ships in `backend/data/vector_store`)*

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

Wait for `Startup complete. Ready to serve requests.` — this loads the embedding model and vector store once at startup.

### 5. Run the frontend

```bash
cd frontend
copy .env.example .env
streamlit run app.py
```

Then open **http://localhost:8501** 🎉

## ⚙️ Environment Variables

| Variable | Location | Description | Default |
|---|---|---|---|
| `EMBEDDING_MODEL` | `backend/.env` | Sentence-transformers model name | `all-MiniLM-L6-v2` |
| `LLM_MODEL` | `backend/.env` | Ollama model tag | `llama3.2:3b` |
| `VECTOR_STORE_PATH` | `backend/.env` | Path to persisted ChromaDB | `data/vector_store` |
| `TOP_K` | `backend/.env` | Chunks retrieved per query | `4` |
| `CORS_ORIGINS` | `backend/.env` | Allowed frontend origin | `http://localhost:8501` |
| `API_BASE_URL` | `frontend/.env` | Backend URL used by the UI | `http://localhost:8000` |

## 🔌 API Reference

### `POST /query`

```bash
curl -X POST http://localhost:8000/query \\
  -H "Content-Type: application/json" \\
  -d '{"question": "What is the attention mechanism in transformers?"}'
```

**Response:**

```json
{
  "answer": "The attention mechanism in transformers is multi-head attention...",
  "sources": ["attention_is_all_you_need.pdf (p.5)", "vision_transformer.pdf (p.9)"]
}
```

### `GET /health`

```json
{ "status": "ok" }
```

## 📊 Evaluation Results

12 test questions (10 in-scope + 2 deliberately out-of-scope) were run against the pipeline — full detail in `data/evaluation_results.csv` and Section 2.6 of the notebook.

<p align="center">
  <img src="https://img.shields.io/badge/Accuracy-12%2F12%20(100%25)-brightgreen?style=for-the-badge" />
</p>

Every in-scope question was answered correctly with grounded citations. Both out-of-scope questions (e.g. *\"What is the capital of France?\"*) were **correctly refused** instead of being answered from the model's own general knowledge — confirming the grounding works as intended.

## 🖼️ Screenshots

| Home | Grounded Answer |
|---|---|
| ![Home page](docs/screenshots/demo1.png) | ![Grounded answer with sources](docs/screenshots/demo2.png) |

| Swagger — Endpoint | Swagger — Response |
|---|---|
| ![Swagger API docs](docs/screenshots/demo3.png) | ![Swagger API docs with answer](docs/screenshots/demo4.png) |

## ✅ Engineering Notes

- `.env` files, raw PDFs, and the large vector store are excluded via `.gitignore`
- Frontend never hard-codes `localhost` — reads `API_BASE_URL` from an environment variable
- The vector store and embedding model load **once** at FastAPI startup (`lifespan`), not on every request
- The prompt explicitly instructs the LLM to refuse rather than answer when context is insufficient
- Backend covered by `pytest` (happy path + invalid-input 422 case)

---

<p align="center">Built as part of a Level 2 Summer Training graduation project.</p>
