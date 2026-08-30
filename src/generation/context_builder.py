def build_context(results):
    """
    Convert retrieved ChromaDB results into
    a clean context string for the LLM.
    """
    context_parts=[]

    documents=results["documents"][0]
    metadatas=results["metadatas"][0]
    distances=results["distances"][0]

    
    for i, (document, metadata, distance) in enumerate(
        zip(documents, metadatas, distances),
        start=1
    ):
        context_parts.append(
            f"[Source {i}]\n"
            f"Document: {metadata['source']}\n"
            f"Department: {metadata['department']}\n"
            f"Chunk ID: {metadata['chunk_id']}\n"
            f"Distance: {distance:.4f}\n"
            f"Content:\n{document}\n"
        )

    return "\n\n".join(context_parts)