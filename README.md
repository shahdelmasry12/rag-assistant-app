# AI/ML Research Assistant – RAG Application

A research assistant application that answers questions about foundational Artificial Intelligence and Machine Learning papers using Retrieval-Augmented Generation (RAG).

## Overview

The project provides a workflow for retrieving relevant passages from a curated collection of 22 AI/ML research papers and generating answers grounded in the retrieved context. It includes a backend API, a Streamlit frontend, paper-download utilities, and notebooks for the retrieval pipeline.

## Features

- Retrieval over a curated AI/ML research-paper collection.
- Semantic search using sentence-transformer embeddings and a ChromaDB vector store.
- LLM-generated answers with supporting paper references.
- Backend API with query and health endpoints.
- Streamlit user interface.
- Evaluation of in-scope and out-of-scope questions.

## Repository Structure

- `backend/` – API and retrieval backend.
- `frontend/` – Streamlit user interface.
- `data/` – project data and evaluation assets.
- `docs/` – documentation and screenshots.
- `notebooks/` – RAG pipeline experiments.
- `download_papers.py` – utility for collecting the research papers.

## Requirements

- Python 3.10+
- Ollama and the model configured by the project (the documented default is `llama3.2:3b`).

## Setup

```bash
git clone https://github.com/shahdelmasry12/rag-assistant-app.git
cd rag-assistant-app
python -m venv .venv
```

Activate the virtual environment, then install the backend and frontend requirements:

```bash
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

Create the environment files from the provided examples (`.env.example`) in the backend and frontend folders, then configure values as needed. Do not commit API keys or other secrets.

## Run

Start the backend:

```bash
cd backend
uvicorn app.main:app --reload
```

In a separate terminal, start the frontend:

```bash
cd frontend
streamlit run app.py
```

Open the local Streamlit URL printed in the terminal (commonly `http://localhost:8501`).

For corpus rebuilding and evaluation details, see the notebooks and project documentation in this repository.

---
Built as an AI & Machine Learning Level 2 training project.
