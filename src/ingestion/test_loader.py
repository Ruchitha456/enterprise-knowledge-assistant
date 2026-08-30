from document_loader import load_document


DATA_DIRECTORY = "data"


documents = load_document(DATA_DIRECTORY)

print(f"Documents loaded: {len(documents)}")

for document in documents:
    print("\n" + "=" * 60)
    print(f"Source: {document['source']}")
    print(f"Department: {document['department']}")
    print(f"File type: {document['file_type']}")
    print(f"Characters: {len(document['text'])}")
    print("Preview:")
    print(document["text"][:300])