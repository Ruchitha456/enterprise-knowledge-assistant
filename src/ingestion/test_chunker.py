from document_loader import load_document
from chunker import chunk_documents

documents=load_document("data")

chunks=chunk_documents(documents,
                       chunk_size=800,
                       chunk_overlap=100
                       )

print(f"Total documents loaded: {len(documents)}")
print(f"Total chunks created: {len(chunks)}")

print("\n" + "=" * 70)

for chunk in chunks[:5]:
    print(f"Source: {chunk['source']}")
    print(f"Chunk ID: {chunk['chunk_id']}")
    print(f"Characters: {len(chunk['text'])}")
    print(f"Preview:\n{chunk['text'][:250]}")
    print("=" * 70)