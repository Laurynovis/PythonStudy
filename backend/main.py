"""
Aplicação FastAPI Principal - Chat com PDF usando RAG
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from config import (
    APP_TITLE,
    APP_VERSION,
    APP_DESCRIPTION,
    ALLOWED_ORIGINS,
    LOG_LEVEL,
)
from api.routes import router

# Configurar logging
logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)

# Carregar variáveis de ambiente
load_dotenv()

# Criar aplicação FastAPI
app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)

# Adicionar CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Evento executado no startup da aplicação"""
    logger.info(f"🚀 {APP_TITLE} iniciado - v{APP_VERSION}")


@app.on_event("shutdown")
async def shutdown_event():
    """Evento executado no shutdown da aplicação"""
    logger.info("🛑 Aplicação encerrada")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8080,
        reload=True,
        log_level=LOG_LEVEL.lower()
    )