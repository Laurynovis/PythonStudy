"""
Componentes reutilizáveis da interface Streamlit
"""

import streamlit as st
from typing import Optional, Callable
from api_client import APIClient
from config import ALLOWED_FILE_TYPES, MAX_FILE_SIZE


def render_header():
    """Renderiza o cabeçalho da aplicação"""
    st.title("📄 Chat com PDF - RAG")
    st.markdown("---")
    st.markdown(
        """
        Bem-vindo ao Chat com PDF! 
        
        **Como funciona:**
        1. 📤 Faça upload de um arquivo PDF na barra lateral
        2. ⚙️ Clique em "Processar PDF"
        3. 💬 Faça perguntas sobre o conteúdo do PDF
        """
    )
    st.markdown("---")


def render_pdf_upload_section() -> Optional[bytes]:
    """
    Renderiza a seção de upload de PDF
    
    Returns:
        Bytes do arquivo PDF ou None
    """
    with st.sidebar:
        st.header("📤 Upload de PDF")
        
        uploaded_file = st.file_uploader(
            "Selecione um arquivo PDF",
            type=ALLOWED_FILE_TYPES,
            help=f"Tamanho máximo: {MAX_FILE_SIZE / (1024*1024):.0f} MB"
        )
        
        if uploaded_file:
            file_size = len(uploaded_file.getvalue()) / (1024 * 1024)
            st.info(f"Arquivo: {uploaded_file.name} ({file_size:.2f} MB)")
            
            return uploaded_file
        
        return None


def process_pdf_button(uploaded_file) -> bool:
    """
    Renderiza o botão de processamento de PDF
    
    Args:
        uploaded_file: Arquivo enviado pelo usuário
        
    Returns:
        True se processado com sucesso, False caso contrário
    """
    if not uploaded_file:
        st.sidebar.warning("📁 Envie um PDF para continuar")
        return False
    
    if st.sidebar.button("⚙️ Processar PDF", use_container_width=True):
        with st.spinner("Processando PDF..."):
            success, message = APIClient.upload_pdf(
                uploaded_file.getvalue(),
                uploaded_file.name
            )
            
            if success:
                st.sidebar.success(f"✅ {message}")
                st.session_state.pdf_processed = True
                return True
            else:
                st.sidebar.error(f"❌ {message}")
                return False
    
    return st.session_state.get("pdf_processed", False)


def render_chat_messages():
    """Renderiza o histórico de mensagens do chat"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Mostrar mensagens existentes
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])


def render_chat_input() -> Optional[str]:
    """
    Renderiza a entrada de chat
    
    Returns:
        String da pergunta ou None
    """
    prompt = st.chat_input(
        "Faça uma pergunta...",
        disabled=not st.session_state.get("pdf_processed", False)
    )
    
    if not st.session_state.get("pdf_processed", False) and prompt is None:
        st.info("💡 Processe um PDF para começar a conversar")
    
    return prompt


def handle_user_message(user_message: str):
    """
    Processa e exibe a mensagem do usuário
    
    Args:
        user_message: Mensagem do usuário
    """
    # Adicionar mensagem do usuário ao estado
    st.session_state.messages.append({"role": "user", "content": user_message})
    
    # Exibir mensagem do usuário
    with st.chat_message("user"):
        st.write(user_message)
    
    # Obter resposta da API
    with st.spinner("Pensando..."):
        success, response_text = APIClient.ask_question(user_message)
    
    # Processar resposta
    if success:
        st.session_state.messages.append({"role": "assistant", "content": response_text})
        with st.chat_message("assistant"):
            st.write(response_text)
    else:
        st.error(f"❌ Erro ao obter resposta: {response_text}")


def render_sidebar_info():
    """Renderiza informações na barra lateral"""
    with st.sidebar:
        st.markdown("---")
        st.markdown("### ℹ️ Informações")
        
        if st.session_state.get("pdf_processed", False):
            st.success("✅ PDF carregado")
            if st.button("🔄 Limpar histórico", use_container_width=True):
                st.session_state.messages = []
                st.session_state.pdf_processed = False
                st.rerun()
        else:
            st.info("⏳ Aguardando PDF...")
        
        st.markdown(
            """
            ---
            **Desenvolvido com:**
            - 🎯 Streamlit
            - 🚀 FastAPI
            - 🤖 LangChain + Groq
            """
        )
