from fastapi import FastAPI, UploadFile, File, HTTPException
from dotenv import load_dotenv
import os

# Imports da lógica que já validamos
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

minhaapi = FastAPI()

# Variável global para manter o banco em memória (em prod usaríamos Redis ou ChromaDB)
vector_store = None
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

@minhaapi.post("/process-pdf")
async def process_pdf(file: UploadFile = File(...)):
    global vector_store
    try:
        pdf_reader = PdfReader(file.file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()

        if not text:
            raise ValueError("O PDF parece estar vazio ou não contém texto legível.")

        text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks =                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          text_splitter.split_text(text)

        # Log de progresso no terminal do Backend
        print(f"PDF lido com sucesso. Gerados {len(chunks)} pedaços de texto.")

        vector_store = FAISS.from_texts(chunks, embeddings)
        
        return {"status": "success", "message": "PDF indexado com sucesso!"}
    except Exception as e:
        
        print(f"ERRO NO BACKEND: {str(e)}") 
        raise HTTPException(status_code=500, detail=str(e))

@minhaapi.post("/ask")
async def ask(data: dict):
    global vector_store
    if not vector_store:
        raise HTTPException(status_code=400, detail="Nenhum PDF processado.")
    
    question = data.get("question")
    
    llm = ChatGroq(model="llama-3.1-8b-instant")
    retriever = vector_store.as_retriever()
    
    prompt = PromptTemplate.from_template(
        "Responda em Português usando o contexto: {context}\nPergunta: {question}"
    )

    chain = (
        {"context": retriever | (lambda docs: "\n\n".join(d.page_content for d in docs)), 
         "question": RunnablePassthrough()}
        | prompt | llm | StrOutputParser()
    )

    response = chain.invoke(question)
    return {"answer": response}