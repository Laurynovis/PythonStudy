"""
Cliente para comunicação com a API FastAPI do backend
"""

import requests
from typing import Optional, Tuple
import streamlit as st
from config import ENDPOINT_PROCESS_PDF, ENDPOINT_ASK, REQUEST_TIMEOUT


class APIClient:
    """Cliente HTTP para interagir com a API"""
    
    @staticmethod
    def upload_pdf(file_bytes: bytes, filename: str) -> Tuple[bool, str]:
        """
        Faz upload de um arquivo PDF para o servidor
        
        Args:
            file_bytes: Conteúdo do arquivo em bytes
            filename: Nome do arquivo
            
        Returns:
            Tuple (sucesso: bool, mensagem: str)
        """
        try:
            files = {"file": (filename, file_bytes, "application/pdf")}
            response = requests.post(
                ENDPOINT_PROCESS_PDF,
                files=files,
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                message = response.json().get("message", "PDF processado com sucesso!")
                return True, message
            else:
                error_detail = response.json().get("detail", "Erro desconhecido")
                return False, f"Erro no servidor: {error_detail}"
                
        except requests.exceptions.Timeout:
            return False, "Timeout: O servidor demorou muito para responder"
        except requests.exceptions.ConnectionError:
            return False, "Erro de conexão: Não foi possível conectar ao servidor"
        except Exception as e:
            return False, f"Erro inesperado: {str(e)}"
    
    @staticmethod
    def ask_question(question: str) -> Tuple[bool, str]:
        """
        Faz uma pergunta ao modelo RAG
        
        Args:
            question: Pergunta do usuário
            
        Returns:
            Tuple (sucesso: bool, resposta_ou_erro: str)
        """
        try:
            response = requests.post(
                ENDPOINT_ASK,
                json={"question": question},
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                answer = response.json().get("answer", "Sem resposta")
                return True, answer
            else:
                error_detail = response.json().get("detail", "Erro desconhecido")
                return False, f"Erro: {error_detail}"
                
        except requests.exceptions.Timeout:
            return False, "Timeout: O servidor demorou muito para responder"
        except requests.exceptions.ConnectionError:
            return False, "Erro de conexão: Não foi possível conectar ao servidor"
        except Exception as e:
            return False, f"Erro inesperado: {str(e)}"
