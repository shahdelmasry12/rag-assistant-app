import logging

from fastapi import APIRouter, HTTPException, Request

from app.schemas.query import QueryRequest, QueryResponse

router = APIRouter()
logger = logging.getLogger("rag_backend")


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/query", response_model=QueryResponse)
def query(request: QueryRequest, req: Request):
    try:
        retrieval_service = req.app.state.retrieval_service
        generation_service = req.app.state.generation_service

        chunks = retrieval_service.retrieve(request.question)
        if not chunks:
            return QueryResponse(
                answer="I don't have enough information in the provided documents to answer this.",
                sources=[],
            )

        answer = generation_service.generate(request.question, chunks)
        sources = [f"{c['source']} (p.{c['page']})" for c in chunks]

        return QueryResponse(answer=answer, sources=sources)

    except Exception as e:
        logger.exception("Query failed")
        raise HTTPException(status_code=500, detail=str(e))