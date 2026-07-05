# Vector Database Configuration
VECTOR_DB = "chromadb"


# Models
EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "qwen2.5:3b"

# ChromaDB
CHROMA_COLLECTION = "querydoc_chunks"
CHROMA_DB_PATH = "chroma_db"

# Retrieval
TOP_K = 5

# Processing
BATCH_SIZE = 64
EMBEDDING_BATCH_SIZE = 100

# Chunking
CHUNK_SIZE = 300          # Number of words per chunk
CHUNK_OVERLAP = 50        # Number of overlapping words



