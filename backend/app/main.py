from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.query import router as query_router
from app.core.config import settings
from app.services.retrieval import RetrievalService
from app.services.generation import GenerationService
from app.utils.logging_config import setup_logging

logger = setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Loading vector store and embedding model...")
    app.state.retrieval_service = RetrievalService()
    app.state.generation_service = GenerationService()
    logger.info("Startup complete. Ready to serve requests.")
    yield
    logger.info("Shutting down.")


app = FastAPI(title="RAG-Powered AI/ML Papers Assistant", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(query_router)