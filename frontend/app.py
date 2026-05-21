"""
Aplicação Streamlit principal - Chat com PDF usando RAG
"""

import streamlit as st
from config import PAGE_TITLE, PAGE_ICON, PAGE_LAYOUT
from ui_components import (
    render_header,
    render_pdf_upload_section,
    process_pdf_button,
    render_chat_messages,
    render_chat_input,
    handle_user_message,
    render_sidebar_info
)


def initialize_session_state():
    """Inicializa o estado da sessão"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = False


def main():
    """Função principal da aplicação"""
    
    # Configurar página
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout=PAGE_LAYOUT
    )
    
    # Inicializar estado
    initialize_session_state()
    
    # Renderizar componentes
    render_header()
    
    # Seção de upload na sidebar
    uploaded_file = render_pdf_upload_section()
    
    # Processar PDF
    pdf_processed = process_pdf_button(uploaded_file)
    
    # Seção de chat
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Renderizar histórico de mensagens
        render_chat_messages()
        
        # Entrada de chat
        user_input = render_chat_input()
        
        # Processar entrada do usuário
        if user_input:
            handle_user_message(user_input)
    
    with col2:
        render_sidebar_info()


if __name__ == "__main__":
    main()