import streamlit as st

from src.generation.rag_pipeline import RAGPipeline


st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Knowledge Assistant")

st.caption(
    "Ask questions about company policies, contracts, pricing, "
    "and other enterprise documents."
)

st.divider()


@st.cache_resource
def load_pipeline():
    return RAGPipeline()


pipeline = load_pipeline()


question = st.text_input(
    "Ask a question",
    placeholder="Example: What is the limit for client meals?"
)


if st.button("Search & Answer", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching the knowledge base..."):

            try:
                result = pipeline.ask(
                    question,
                    top_k=5
                )

                answer = result["answer"]
                results = result["results"]

                st.subheader("Answer")
                st.write(answer)

                st.divider()

                st.subheader("Retrieved Sources")

                documents = results["documents"][0]
                metadatas = results["metadatas"][0]
                distances = results["distances"][0]

                for i, (document, metadata, distance) in enumerate(
                    zip(documents, metadatas, distances),
                    start=1
                ):

                    with st.expander(
                        f"Source {i}: {metadata['source']}"
                    ):

                        st.write(
                            f"**Department:** {metadata['department']}"
                        )

                        st.write(
                            f"**Chunk ID:** {metadata['chunk_id']}"
                        )

                        st.write(
                            f"**Distance:** {distance:.4f}"
                        )

                        st.write("**Content:**")
                        st.write(document)

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")