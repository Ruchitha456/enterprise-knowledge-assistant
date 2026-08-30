from src.retrieval.embeddings import EmbeddingModel
from src.retrieval.vector_store import VectorStore

embedding_model = EmbeddingModel()
vector_store = VectorStore()

TEST_CASES = [
    {
        "id": 1,
        "question": "What is the limit for client meals?",
        "expected_source": "Finance\\ExpensePolicy.pdf",
        "answer_expected": True ,
    },
    {
        "id": 2,
        "question": "What are the rules for international business travel?",
        "expected_source": "Finance\\TravelPolicy.docx",
        "answer_expected": True ,
    },
    {
        "id": 3,
        "question": "What is the current OrbitSuite pricing?",
        "expected_source": "Sales\\Pricing2026.pdf",
        "answer_expected": True ,
    },
    {
        "id": 4,
        "question": "What is the company's policy for pet insurance?",
        "expected_source": None,
        "answer_expected": False ,
    },
    {
        "id": 5,
        "question": "What is the limit?",
        "expected_source": None,
        "answer_expected": False ,
    },
]

TOP_K =5

def reciprocal_rank(retrieved_sources, expected_source):
    """
    Calculate Reciprocal Rank.

    Example:
    Rank 1 -> 1/1 = 1.0
    Rank 2 -> 1/2 = 0.5
    Rank 3 -> 1/3 = 0.333
    """
    if expected_source is None:
        return 0.0

    for rank, source in enumerate(retrieved_sources, start=1):
        if source == expected_source:
            return 1 / rank

    return 0.0
def evaluate():

    hit_at_1 = 0
    hit_at_3 = 0
    hit_at_5 = 0

    reciprocal_ranks = []

    abstention_correct = 0
    abstention_total = 0

    print("\n" + "=" * 80)
    print("RAG RETRIEVAL EVALUATION")
    print("=" * 80)

    for test in TEST_CASES:

        question = test["question"]
        expected_source = test["expected_source"]
        answer_expected = test["answer_expected"]

        query_embedding = embedding_model.embed_query(question)

        results = vector_store.search(
            query_embedding,
            top_k=TOP_K
        )

        metadata_results = results["metadatas"][0]

        retrieved_sources = [
            metadata["source"]
            for metadata in metadata_results
        ]
        # Retrieval metrics
      

        if expected_source is not None:

            if expected_source in retrieved_sources[:1]:
                hit_at_1 += 1

            if expected_source in retrieved_sources[:3]:
                hit_at_3 += 1

            if expected_source in retrieved_sources[:5]:
                hit_at_5 += 1

            reciprocal_ranks.append(
                reciprocal_rank(
                    retrieved_sources,
                    expected_source
                )
            )

        # --------------------------------------------------
        # Abstention evaluation
        # --------------------------------------------------

        if not answer_expected:

            abstention_total += 1

            # For now, we consider retrieval unsuccessful
            # when the expected source is None.
            #
            # Later we will improve this with a
            # similarity threshold.

            if expected_source is None:
                abstention_correct += 1

        # --------------------------------------------------
        # Print test result
        # --------------------------------------------------

        print("\n" + "-" * 80)

        print(f"Test {test['id']}")
        print(f"Question: {question}")
        print(f"Expected Source: {expected_source}")

        print("\nRetrieved Sources:")

        for rank, source in enumerate(
            retrieved_sources,
            start=1
        ):
            print(f"{rank}. {source}")

        if expected_source is not None:

            rr = reciprocal_rank(
                retrieved_sources,
                expected_source
            )

            print(f"\nHit@1: {expected_source in retrieved_sources[:1]}")
            print(f"Hit@3: {expected_source in retrieved_sources[:3]}")
            print(f"Hit@5: {expected_source in retrieved_sources[:5]}")
            print(f"Reciprocal Rank: {rr:.3f}")

        else:

            print("\nExpected: No relevant document")

    # ------------------------------------------------------
    # Final metrics
    # ------------------------------------------------------

    retrieval_total = sum(
        1
        for test in TEST_CASES
        if test["expected_source"] is not None
    )

    hit1_rate = hit_at_1 / retrieval_total
    hit3_rate = hit_at_3 / retrieval_total
    hit5_rate = hit_at_5 / retrieval_total

    mrr = (
        sum(reciprocal_ranks) / len(reciprocal_ranks)
        if reciprocal_ranks
        else 0.0
    )

    abstention_accuracy = (
        abstention_correct / abstention_total
        if abstention_total
        else 0.0
    )

    print("\n")
    print("=" * 80)
    print("FINAL RETRIEVAL METRICS")
    print("=" * 80)

    print(f"Hit@1 : {hit1_rate:.2%}")
    print(f"Hit@3 : {hit3_rate:.2%}")
    print(f"Hit@5 : {hit5_rate:.2%}")
    print(f"MRR   : {mrr:.3f}")

    print("\n")
    print("ABSTENTION EVALUATION")
    print("=" * 80)

    print(
        f"Abstention Accuracy: "
        f"{abstention_accuracy:.2%}"
    )

    print("\n" + "=" * 80)
    print("Evaluation Complete")
    print("=" * 80)


if __name__ == "__main__":
    evaluate()


