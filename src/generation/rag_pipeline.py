from src.retrieval.embeddings import EmbeddingModel
from src.retrieval.vector_store import VectorStore
from src.generation.context_builder import build_context
from src.generation.llm_client import LLMClient
from src.generation.prompt import build_prompt


class RAGPipeline:
    """
    End-to-end Retrieval-Augmented Generation pipeline.

    Flow:
        Question
            ↓
        Query Embedding
            ↓
        ChromaDB Retrieval
            ↓
        Context Construction
            ↓
        Grounded Prompt
            ↓
        LLM
            ↓
        Final Answer
    """

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()
        self.llm = LLMClient()

    def retrieve(self, question, top_k):
        """Retrieve relevant chunks from ChromaDB."""
        query_embedding = self.embedding_model.embed_query(question)

        results = self.vector_store.search(
            query_embedding,
            top_k=top_k
        )

        return results

    def ask(self, question, top_k=5):
        """
        Complete RAG pipeline:
        retrieve → build context → generate answer.
        """

        results = self.retrieve(
            question,
            top_k=top_k
        )

        context = build_context(results)

        prompt = build_prompt(
            question,
            context
        )

        answer = self.llm.generate(prompt)

        return {
            "question": question,
            "answer": answer,
            "results": results,
            "prompt": prompt
        }