from src.retrieval.embeddings import EmbeddingModel
from src.retrieval.vector_store import VectorStore

embedding_model = EmbeddingModel()
vector_store = VectorStore()

query = "what is the limit for client meals?"

query_embedding = embedding_model.embed_query(query)

results = vector_store.search(query_embedding, top_k=5)

print("\n" + "=" * 70)
print("SEARCH RESULTS")
print("=" * 70)

documents = results['documents'][0]
metadatas = results['metadatas'][0]
distances = results['distances'][0]

for i,(document,metadata,distance) in enumerate(zip(documents,metadatas,distances),start=1):
    print(f"\nRank: {i}")
    print(f"Source: {metadata['source']}")
    print(f"Department: {metadata['department']}")
    print(f"Chunk ID: {metadata['chunk_id']}")
    print(f"Distance: {distance}")

    print("\nText:")
    print(document[:500])

    print("-" * 70)