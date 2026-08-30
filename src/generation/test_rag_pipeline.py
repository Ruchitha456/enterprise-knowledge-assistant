from src.generation.rag_pipeline import RAGPipeline

pipeline=RAGPipeline()

question="What is the limit for client meals?"

result=pipeline.ask(question,top_k=5)

print("\n" + "=" * 80)
print("QUESTION")
print("=" * 80)

print(result["question"])

print("\n" + "=" * 80)
print("ANSWER")
print("=" * 80)

print(result["answer"])

print("\n" + "=" * 80)
print("SOURCES")
print("=" * 80)

documents=result["results"]["documents"][0]
metadatas=result["results"]["metadatas"][0]
distance=result["results"]["distances"][0]

for i , metadata in enumerate(metadatas):
    print(
         f"{i+1}.",
         f"{metadata['source']}"
         f"(distance={distance[i]:.4f})"
    )

print("\n" + "=" * 80)
print("RAG PIPELINE TEST COMPLETE")
print("=" * 80)

