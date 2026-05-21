"""
Configurações centralizadas do Backend FastAPI
"""

import os
from dotenv import load_dotenv

load_dotenv()

# FastAPI Config
APP_TITLE = "Chat com PDF - RAG API"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "API para processamento de PDFs com RAG (Retrieval-Augmented Generation)"

# Modelos e Embeddings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama-3.1-8b-instant"

# Processamento de Texto
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# CORS (para comunicação com frontend)
ALLOWED_ORIGINS = [
    "http://localhost:8501",
    "http://127.0.0.1:8501",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Validação de Upload
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
ALLOWED_FILE_TYPES = {"pdf"}

# Groq API
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
