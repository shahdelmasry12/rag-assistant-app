import ollama

from app.core.config import settings

PROMPT_TEMPLATE = """You are a research assistant answering questions about AI/ML papers.
Answer the question using ONLY the context below. Do not use any outside knowledge.

If the answer is not contained in the context, reply exactly:
"I don't have enough information in the provided documents to answer this."

--- CONTEXT ---
{context}
--- END CONTEXT ---

Question: {question}

Answer:"""


class GenerationService:
    def build_prompt(self, question: str, chunks: list[dict]) -> str:
        context = "\n\n".join(
            f"[{c['source']}, p.{c['page']}]\n{c['text']}"
            for c in chunks
        )
        return PROMPT_TEMPLATE.format(context=context, question=question)

    def generate(self, question: str, chunks: list[dict]) -> str:
        prompt = self.build_prompt(question, chunks)
        response = ollama.chat(
            model=settings.llm_model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response["message"]["content"]