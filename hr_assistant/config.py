
"""
01 · config — every setting, read from .env.
Everything imports this.

config.py holds values only (keys, URLs, model IDs, sizes).
The system-prompt text lives in prompts.py.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ==============================
# GCP
# ==============================

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION", "asia-south1")

# ==============================
# ENV VAR / SECRETS
# ==============================

JINA_API_KEY = os.getenv("JINA_API_KEY")

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# ==============================
# CLOUD STORAGE
# ==============================

GCS_BUCKET_NAME = os.getenv("GCS_BUCKET_NAME")

# Raw zone
GCS_PREFIX = "raw/hr-policies/"
NOISE_GCS_PREFIX = "raw/other-data/"

# Processed zone
PROCESSED_HR_PREFIX = "processed/hr-policies/"
PROCESSED_NOISE_PREFIX = "processed/other-data/"

# ==============================
# QDRANT
# ==============================

QDRANT_COLLECTION_NAME = os.getenv(
    "QDRANT_COLLECTION_NAME",
    "HR_POLICIES"
)

QDRANT_NOISY_COLLECTION_NAME = os.getenv(
    "QDRANT_NOISY_COLLECTION_NAME",
    "hr_policies_noisy_demo"
)

# ==============================
# MODELS
# ==============================

LLM_MODEL_NAME = os.getenv(
    "LLM_MODEL_NAME",
    "gemini-2.5-flash"
)

EMBEDDING_MODEL_NAME = os.getenv(
    "JINA_EMBEDDING_MODEL_NAME",
    "jina-embeddings-v5-text-small"
)

RERANKER_MODEL_NAME = os.getenv(
    "JINA_RERANKER",
    "jina-reranker-v3.5"
)

# ==============================
# CHUNK / TEXT SPLITTING
# ==============================

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 60))

# ==============================
# RETRIEVAL RESULTS
# ==============================

TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", 5))

RERANK_CANDIDATE_K = int(
    os.getenv("RERANK_CANDIDATE_K", 12)
)

# ==============================
# LANGSMITH
# ==============================

LANGSMITH_TRACING = os.getenv(
    "LANGSMITH_TRACING", "false"
)

LANGSMITH_ENDPOINT = os.getenv(
    "LANGSMITH_ENDPOINT",
    "https://api.smith.langchain.com"
)

LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

LANGSMITH_PROJECT = os.getenv(
    "LANGSMITH_PROJECT",
    os.getenv("LANGSMITH_AGENT_ID", "hr-policy-assistant")
)

LANGSMITH_AGENT_ENVIRONMENT = os.getenv(
    "LANGSMITH_AGENT_ENVIRONMENT", "local"
)


# ==============================
# VALIDATION
# ==============================

def check_api_keys() -> None:
    """Stop early with a clear message if required configuration is missing."""

    missing = [
        name
        for name, value in [
            ("PROJECT_ID", PROJECT_ID),
            ("JINA_API_KEY", JINA_API_KEY),
            ("QDRANT_URL", QDRANT_URL),
            ("QDRANT_API_KEY", QDRANT_API_KEY),
            ("GCS_BUCKET_NAME", GCS_BUCKET_NAME),
        ]
        if not value
    ]

    if missing:
        raise ValueError(
            f"Missing required .env values: {', '.join(missing)}"
        )
    else:
        print("All OK")

