"""
Configurações centralizadas da aplicação Streamlit
"""

import os
from dotenv import load_dotenv

load_dotenv()

# URLs e Endpoints da API
API_BASE_URL = os.getenv("API_URL", "http://localhost:8080")
ENDPOINT_PROCESS_PDF = f"{API_BASE_URL}/process-pdf"
ENDPOINT_ASK = f"{API_BASE_URL}/ask"

# Configurações da Página
PAGE_TITLE = "Chat com PDF"
PAGE_ICON = "📄"
PAGE_LAYOUT = "wide"

# Configurações de Upload
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
ALLOWED_FILE_TYPES = ["pdf"]

# Configurações de Chat
INITIAL_CHAT_MESSAGE = "Olá! 👋 Envie um PDF para começar a conversar com ele."

# Timeouts
REQUEST_TIMEOUT = 30
