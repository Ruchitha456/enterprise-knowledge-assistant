from embeddings import EmbeddingModel


embedding_model = EmbeddingModel()


texts = [
    "Employees can claim reimbursement for approved business travel.",
    "The company requires employees to use strong passwords."
]


embeddings = embedding_model.embed_documents(texts)


print("\nNumber of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))

print("\nFirst embedding preview:")
print(embeddings[0][:10])