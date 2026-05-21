"""
Rotas da API FastAPI
"""

import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from models import PDFProcessResponse, QuestionRequest, AnswerResponse
from services.pdf_service import PDFService
from services.llm_service import RAGService
from config import CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL, LLM_MODEL

logger = logging.getLogger(__name__)
router = APIRouter()

# Instâncias globais dos serviços
pdf_service = PDFService(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
rag_service = RAGService(embedding_model=EMBEDDING_MODEL, llm_model=LLM_MODEL)


@router.post("/process-pdf", response_model=PDFProcessResponse)
async def process_pdf(file: UploadFile = File(...)):
    """
    Processa um arquivo PDF e indexa seu conteúdo
    
    Args:
        file: Arquivo PDF enviado pelo cliente
        
    Returns:
        PDFProcessResponse com status e número de chunks
    """
    try:
        # Validar tipo de arquivo
        if file.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail="Apenas arquivos PDF são permitidos"
            )
        
        # Ler conteúdo do arquivo
        file_bytes = await file.read()
        
        if not file_bytes:
            raise HTTPException(
                status_code=400,
                detail="Arquivo vazio"
            )
        
        logger.info(f"Processando PDF: {file.filename}")
        
        # Processar PDF
        chunks, chunk_count = pdf_service.process_pdf(file_bytes)
        
        # Indexar no vector store
        rag_service.index_documents(chunks)
        
        logger.info(f"PDF {file.filename} processado com sucesso. {chunk_count} chunks criados.")
        
        return PDFProcessResponse(
            status="success",
            message=f"PDF '{file.filename}' indexado com sucesso!",
            chunks_count=chunk_count
        )
        
    except HTTPException:
        raise
    except ValueError as e:
        logger.error(f"Erro de validação: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Erro ao processar PDF: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar PDF: {str(e)}"
        )


@router.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """
    Faz uma pergunta ao modelo RAG
    
    Args:
        request: Requisição contendo a pergunta
        
    Returns:
        AnswerResponse com a resposta gerada
    """
    try:
        # Validar se há documentos indexados
        if not rag_service.is_indexed():
            raise HTTPException(
                status_code=400,
                detail="Nenhum PDF foi processado. Por favor, envie um PDF primeiro."
            )
        
        question = request.question.strip()
        
        if not question:
            raise HTTPException(
                status_code=400,
                detail="Pergunta não pode estar vazia"
            )
        
        logger.info(f"Pergunta recebida: {question}")
        
        # Obter resposta
        answer = rag_service.get_answer(question)
        
        return AnswerResponse(
            answer=answer,
            success=True
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erro ao responder pergunta: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar pergunta: {str(e)}"
        )


@router.post("/reset")
async def reset_vector_store():
    """
    Reseta o vector store (limpa os PDFs indexados)
    
    Returns:
        Mensagem de confirmação
    """
    try:
        rag_service.reset()
        logger.info("Vector store resetado")
        return {"status": "success", "message": "Vector store resetado com sucesso"}
    except Exception as e:
        logger.error(f"Erro ao resetar vector store: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """
    Verifica a saúde da API
    
    Returns:
        Status de saúde
    """
    return {
        "status": "ok",
        "pdf_indexed": rag_service.is_indexed()
    }
