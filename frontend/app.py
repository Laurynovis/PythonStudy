import streamlit as st
import requests

st.set_page_config(page_title="Client - Chat PDF")

st.title("Rag brabo")

# URL do seu Backend FastAPI
API_URL = "http://localhost:8000"

with st.sidebar:
    uploaded_file = st.file_uploader("Upload do PDF", type="pdf")
    if st.button("Processar no Servidor"):
        if uploaded_file:
            # Envia o arquivo via POST para o endpoint do FastAPI
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            response = requests.post(f"{API_URL}/process-pdf", files=files)
            
            if response.status_code == 200:
                st.success(response.json().get("message"))
            else:
                # Mostra o erro exato que veio do servidor
                erro_detalhe = response.json().get("detail", "Erro desconhecido")
                st.error(f"Erro no Servidor: {erro_detalhe}")
            st.success(response.json()["message"])

# Histórico de Chat (Lógica local do Front)
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

prompt = st.chat_input("Pergunte algo...")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Faz a requisição para o endpoint de pergunta
    res = requests.post(f"{API_URL}/ask", json={"question": prompt})
    answer = res.json()["answer"]

    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})