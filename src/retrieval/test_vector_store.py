from src.ingestion.document_loader import load_document
from src.ingestion.chunker import chunk_documents
from src.retrieval.embeddings import EmbeddingModel
from src.retrieval.vector_store import VectorStore


# 1. Load documents
documents = load_document("data")

print(f"Documents loaded: {len(documents)}")


# 2. Create chunks
chunks = chunk_documents(
    documents,
    chunk_size=800,
    chunk_overlap=100
)

print(f"Chunks created: {len(chunks)}")


# 3. Create embeddings
embedding_model = EmbeddingModel()

texts = [chunk["text"] for chunk in chunks]

embeddings = embedding_model.embed_documents(texts)

print(f"Embeddings created: {len(embeddings)}")
print(f"Embedding dimensions: {len(embeddings[0])}")


# 4. Store in ChromaDB
vector_store = VectorStore()

vector_store.add_documents(
    chunks,
    embeddings
)

print("\nDocuments successfully stored in ChromaDB.")