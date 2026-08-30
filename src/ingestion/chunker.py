from typing import List,Dict

def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> List[str]:
    """Split text into overlapping chunks."""
    if not text.strip():
        return []

    if chunk_overlap >= chunk_size:
        raise ValueError("Chunk overlap cannot be equal to or larger than chunk size.")

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)
        if end == text_length:
            break
        start = end - chunk_overlap

    return chunks


def chunk_documents(
    documents: List[Dict],
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> List[Dict]:
    """Chunk all loaded documents while preserving metadata."""
    chunked_documents = []

    for document in documents:
        chunks = chunk_text(
            document["text"],
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        for index, chunk in enumerate(chunks):
            chunked_documents.append(
                {
                    "text": chunk,
                    "source": document["source"],
                    "department": document["department"],
                    "file_type": document["file_type"],
                    "chunk_id": index,
                }
            )

    return chunked_documents

        
         