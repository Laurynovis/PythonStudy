"""
Modelos Pydantic para validação de dados
"""

from pydantic import BaseModel, Field
from typing import Optional


class PDFProcessResponse(BaseModel):
    """Resposta do processamento de PDF"""
    status: str = Field(..., description="Status do processamento")
    message: str = Field(..., description="Mensagem de retorno")
    chunks_count: Optional[int] = Field(None, description="Número de chunks criados")


class QuestionRequest(BaseModel):
    """Requisição de pergunta ao modelo RAG"""
    question: str = Field(..., min_length=1, description="Pergunta do usuário")


class AnswerResponse(BaseModel):
    """Resposta do modelo RAG"""
    answer: str = Field(..., description="Resposta gerada pelo modelo")
    success: bool = Field(default=True, description="Indica sucesso da operação")


class ErrorResponse(BaseModel):
    """Resposta de erro"""
    detail: str = Field(..., description="Descrição do erro")
    status_code: int = Field(..., description="Código HTTP do erro")
