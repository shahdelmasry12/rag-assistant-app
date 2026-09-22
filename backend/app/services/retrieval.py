import chromadb
from sentence_transformers import SentenceTransformer

from app.core.config import settings


class RetrievalService:
    def __init__(self):
        self.embedding_model = SentenceTransformer(settings.embedding_model)
        self.client = chromadb.PersistentClient(path=settings.vector_store_path)
        self.collection = self.client.get_collection(settings.collection_name)

    def retrieve(self, question: str, k: int | None = None) -> list[dict]:
        k = k or settings.top_k
        q_embedding = self.embedding_model.encode([question]).tolist()
        results = self.collection.query(query_embeddings=q_embedding, n_results=k)

        hits = []
        for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
            hits.append({
                "text": doc,
                "source": meta["source"],
                "page": meta["page"],
            })
        return hits