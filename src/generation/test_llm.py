from src.generation.llm_client import LLMClient

llm=LLMClient()

response=llm.generate(
      "In one sentence, explain what Retrieval-Augmented Generation (RAG) is."
)

print("=" * 80)
print("LLM RESPONSE")
print("=" * 80)
print(response)
