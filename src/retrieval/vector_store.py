import chromadb


COLLECTION_NAME = "enterprise_knowledge"


class VectorStore:

    def __init__(self, persist_directory="chroma_db"):

        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    def add_documents(self, chunks, embeddings):

        ids = []
        documents = []
        metadatas = []

        for index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):

            ids.append(
                f"{chunk['source']}_{chunk['chunk_id']}_{index}"
            )

            documents.append(chunk["text"])

            metadatas.append(
                {
                    "source": chunk["source"],
                    "department": chunk["department"],
                    "file_type": chunk["file_type"],
                    "chunk_id": chunk["chunk_id"]
                }
            )

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings.tolist(),
            metadatas=metadatas
        )

    def search(self, query_embedding, top_k=5):

        results = self.collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=top_k
        )

        return results