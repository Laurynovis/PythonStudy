"""
Serviço de LLM e Vector Store (RAG)
"""

import logging
from typing import List, Optional
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

logger = logging.getLogger(__name__)


class RAGService:
    """Serviço de Retrieval-Augmented Generation usando FAISS e Groq"""
    
    def __init__(self, embedding_model: str = "all-MiniLM-L6-v2", llm_model: str = "llama-3.1-8b-instant"):
        """
        Inicializa o serviço RAG
        
        Args:
            embedding_model: Nome do modelo de embeddings
            llm_model: Nome do modelo LLM do Groq
        """
        self.embedding_model_name = embedding_model
        self.llm_model_name = llm_model
        self.embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
        self.vector_store: Optional[FAISS] = None
        self.llm = ChatGroq(model=llm_model)
        
        logger.info(f"RAG Service inicializado com {embedding_model} e {llm_model}")
    
    def index_documents(self, chunks: List[str]) -> bool:
        """
        Indexa chunks de documentos no vector store
        
        Args:
            chunks: Lista de textos para indexar
            
        Returns:
            True se indexado com sucesso
            
        Raises:
            ValueError: Se a lista de chunks estiver vazia
        """
        try:
            if not chunks:
                raise ValueError("Lista de chunks não pode estar vazia")
            
            self.vector_store = FAISS.from_texts(chunks, self.embeddings)
            logger.info(f"Indexados {len(chunks)} chunks no FAISS")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao indexar documentos: {str(e)}")
            raise
    
    def is_indexed(self) -> bool:
        """
        Verifica se há documentos indexados
        
        Returns:
            True se houver documentos indexados
        """
        return self.vector_store is not None
    
    def get_answer(self, question: str) -> str:
        """
        Obtém resposta para uma pergunta usando RAG
        
        Args:
            question: Pergunta do usuário
            
        Returns:
            Resposta gerada pelo modelo
            
        Raises:
            ValueError: Se não houver documentos indexados
            Exception: Se houver erro ao processar a pergunta
        """
        try:
            if not self.is_indexed():
                raise ValueError("Nenhum documento foi indexado. Processe um PDF primeiro.")
            
            # Obter retriever
            retriever = self.vector_store.as_retriever()
            
            # Criar prompt
            prompt = PromptTemplate.from_template(
                "Responda em Português de forma clara e concisa usando o contexto fornecido.\n\n"
                "Contexto: {context}\n\n"
                "Pergunta: {question}"
            )
            
            # Criar chain RAG
            chain = (
                {
                    "context": retriever | (lambda docs: "\n\n".join(d.page_content for d in docs)),
                    "question": RunnablePassthrough()
                }
                | prompt
                | self.llm
                | StrOutputParser()
            )
            
            # Invocar chain
            response = chain.invoke(question)
            logger.info(f"Resposta gerada para pergunta: {question[:50]}...")
            
            return response
            
        except Exception as e:
            logger.error(f"Erro ao obter resposta: {str(e)}")
            raise
    
    def reset(self):
        """Reseta o vector store"""
        self.vector_store = None
        logger.info("Vector store resetado")
