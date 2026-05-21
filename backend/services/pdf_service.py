"""
Serviço de processamento de PDFs
"""

import logging
from io import BytesIO
from typing import List, Tuple
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter

logger = logging.getLogger(__name__)


class PDFService:
    """Serviço para processar e extrair texto de PDFs"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Inicializa o serviço de PDF
        
        Args:
            chunk_size: Tamanho de cada chunk de texto
            chunk_overlap: Sobreposição entre chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    
    @staticmethod
    def extract_text_from_pdf(file_bytes: bytes) -> str:
        """
        Extrai texto de um arquivo PDF
        
        Args:
            file_bytes: Conteúdo do arquivo PDF em bytes
            
        Returns:
            Texto extraído do PDF
            
        Raises:
            ValueError: Se o PDF estiver vazio ou sem texto legível
        """
        try:
            pdf_reader = PdfReader(BytesIO(file_bytes))
            text = ""
            
            if not pdf_reader.pages:
                raise ValueError("PDF não contém páginas")
            
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            
            if not text or not text.strip():
                raise ValueError("O PDF parece estar vazio ou não contém texto legível")
            
            return text
            
        except Exception as e:
            logger.error(f"Erro ao extrair texto do PDF: {str(e)}")
            raise
    
    def split_text_into_chunks(self, text: str) -> Tuple[List[str], int]:
        """
        Divide o texto em chunks para embeddings
        
        Args:
            text: Texto a ser dividido
            
        Returns:
            Tuple (lista de chunks, número de chunks)
        """
        try:
            chunks = self.text_splitter.split_text(text)
            
            if not chunks:
                raise ValueError("Texto não pôde ser dividido em chunks")
            
            logger.info(f"Texto dividido em {len(chunks)} chunks")
            return chunks, len(chunks)
            
        except Exception as e:
            logger.error(f"Erro ao dividir texto: {str(e)}")
            raise
    
    def process_pdf(self, file_bytes: bytes) -> Tuple[List[str], int]:
        """
        Processa um arquivo PDF completo
        
        Args:
            file_bytes: Conteúdo do arquivo PDF em bytes
            
        Returns:
            Tuple (lista de chunks, número de chunks)
        """
        try:
            # Extrair texto
            text = self.extract_text_from_pdf(file_bytes)
            logger.info(f"Texto extraído: {len(text)} caracteres")
            
            # Dividir em chunks
            chunks, count = self.split_text_into_chunks(text)
            
            return chunks, count
            
        except Exception as e:
            logger.error(f"Erro ao processar PDF: {str(e)}")
            raise
