
from hr_assistant import config
import os

print("\n========== CONFIGURATION CHECK ==========\n")

# 1. Environment variables
print("[1] ENVIRONMENT VARIABLES")

config.check_api_keys()
print("PASS: Required environment variables loaded")

# 2. GCP
print("\n[2] GCP CONFIGURATION")

print("PROJECT_ID:", config.PROJECT_ID)
print("LOCATION:", config.LOCATION)
print("GCS_BUCKET_NAME:", config.GCS_BUCKET_NAME)

# 3. Qdrant
print("\n[3] QDRANT CONFIGURATION")

print("QDRANT_URL:", config.QDRANT_URL)
print("COLLECTION:", config.QDRANT_COLLECTION_NAME)
print("NOISY COLLECTION:", config.QDRANT_NOISY_COLLECTION_NAME)

# 4. Jina
print("\n[4] JINA CONFIGURATION")

print("API KEY:", "Loaded" if config.JINA_API_KEY else "Missing")
print("EMBEDDING MODEL:", config.EMBEDDING_MODEL_NAME)
print("RERANKER MODEL:", config.RERANKER_MODEL_NAME)

# 5. LangSmith
print("\n[5] LANGSMITH CONFIGURATION")

print("TRACING:", config.LANGSMITH_TRACING)
print("ENDPOINT:", config.LANGSMITH_ENDPOINT)
print("PROJECT:", config.LANGSMITH_PROJECT)
print("API KEY:", "Loaded" if config.LANGSMITH_API_KEY else "Missing")

# 6. Chunking
print("\n[6] RETRIEVAL CONFIGURATION")

print("CHUNK SIZE:", config.CHUNK_SIZE)
print("CHUNK OVERLAP:", config.CHUNK_OVERLAP)
print("TOP K:", config.TOP_K_RESULTS)
print("RERANK CANDIDATE K:", config.RERANK_CANDIDATE_K)

print("\n========== CHECK COMPLETED ==========\n")
