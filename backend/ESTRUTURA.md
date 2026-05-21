# Estrutura do Backend FastAPI

## 📁 Organização dos Arquivos

```
backend/
├── main.py                    # 🎯 Arquivo principal (ponto de entrada)
├── config.py                  # ⚙️  Configurações centralizadas
├── models.py                  # 📊 Modelos Pydantic para validação
├── services/
│   ├── __init__.py
│   ├── pdf_service.py         # 📄 Serviço de processamento de PDFs
│   └── llm_service.py         # 🤖 Serviço de RAG (LLM + Vector Store)
├── api/
│   ├── __init__.py
│   └── routes.py              # 🔌 Rotas e endpoints da API
├── requirements.txt           # 📦 Dependências
└── .env                       # 🔐 Variáveis de ambiente
```

## 🎯 Responsabilidades de Cada Arquivo

### `main.py`
- Inicializa a aplicação FastAPI
- Configura CORS
- Inclui as rotas
- Gerencia eventos de startup/shutdown
- Limpo e focado em configuração

### `config.py`
- Centraliza todas as configurações
- URLs, modelos, tamanhos de chunk
- Constantes da aplicação
- Fácil de manter e modificar

### `models.py`
- Define modelos Pydantic para validação
- `PDFProcessResponse` - Resposta do processamento
- `QuestionRequest` - Requisição de pergunta
- `AnswerResponse` - Resposta gerada
- Documentação automática no Swagger

### `services/pdf_service.py`
- **PDFService**: Processa arquivos PDF
  - `extract_text_from_pdf()` - Extrai texto
  - `split_text_into_chunks()` - Divide em chunks
  - `process_pdf()` - Orquestra o processo

### `services/llm_service.py`
- **RAGService**: Gerencia RAG (Retrieval-Augmented Generation)
  - `index_documents()` - Indexa chunks no FAISS
  - `get_answer()` - Obtém resposta para pergunta
  - `is_indexed()` - Verifica se há documentos
  - `reset()` - Reseta o vector store

### `api/routes.py`
- Define todos os endpoints da API
- **POST /process-pdf** - Processa um PDF
- **POST /ask** - Faz uma pergunta
- **POST /reset** - Reseta o vector store
- **GET /health** - Verifica saúde da API
- Tratamento robusto de erros
- Logging detalhado

## 🚀 Como Usar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na pasta `backend/`:

```env
GROQ_API_KEY=sua_chave_api_aqui
LOG_LEVEL=INFO
```

### 3. Executar o Servidor

```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8080
```

Ou use o arquivo principal:

```bash
python main.py
```

### 4. Acessar Documentação

- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc
- **Health Check**: http://localhost:8080/health

## ✨ Melhorias Implementadas

✅ **Separação de Responsabilidades**: Cada classe tem seu propósito
✅ **Configuração Centralizada**: Fácil manter e mudar configurações
✅ **Modelos Pydantic**: Validação automática de dados
✅ **Tratamento de Erros**: Mensagens claras e status codes apropriados
✅ **Logging**: Rastreamento completo de operações
✅ **CORS**: Permite comunicação com frontend
✅ **Documentação**: Docstrings em todas as funções
✅ **Type Hints**: Melhor intellisense e verificação
✅ **Validação de Input**: Arquivo vazio, PDF vazio, etc
✅ **Escalabilidade**: Fácil adicionar novos serviços
✅ **Rotas Modularizadas**: Separadas em arquivo dedicado
✅ **Health Check**: Endpoint para monitoramento

## 🐛 Bugs Corrigidos do Código Original

1. ❌ **Linha com espaços estranhos**: Linha 39 estava cheia de espaços (CORRIGIDO)
2. ❌ **Variável global**: `vector_store` agora é gerenciada pelo `RAGService`
3. ❌ **Falta de logging**: Agora há logging detalhado
4. ❌ **Sem validação de tipo**: Agora valida `content_type`
5. ❌ **Reinicialização de LLM**: Agora usa instância única
6. ❌ **Sem tratamento de arquivo vazio**: Agora valida
7. ❌ **Sem CORS**: Agora configurable
8. ❌ **Sem health check**: Agora tem endpoint `/health`

## 📚 Fluxo de Processamento

```
1. Cliente envia PDF
   ↓
2. PDFService extrai texto
   ↓
3. PDFService divide em chunks
   ↓
4. RAGService indexa no FAISS
   ↓
5. Cliente faz pergunta
   ↓
6. RAGService recupera chunks relevantes
   ↓
7. RAGService passa para LLM (Groq)
   ↓
8. LLM gera resposta em Português
   ↓
9. Resposta retornada ao cliente
```

## 🔄 Endpoints Detalhados

### POST /process-pdf
**Processa um arquivo PDF**

Request:
```
form-data:
  file: <arquivo.pdf>
```

Response:
```json
{
  "status": "success",
  "message": "PDF 'documento.pdf' indexado com sucesso!",
  "chunks_count": 42
}
```

### POST /ask
**Faz uma pergunta ao modelo**

Request:
```json
{
  "question": "Qual é o tema principal do documento?"
}
```

Response:
```json
{
  "answer": "O documento aborda...",
  "success": true
}
```

### POST /reset
**Reseta o vector store**

Response:
```json
{
  "status": "success",
  "message": "Vector store resetado com sucesso"
}
```

### GET /health
**Verifica saúde da API**

Response:
```json
{
  "status": "ok",
  "pdf_indexed": true
}
```

## 🔧 Personalizações

Você pode facilmente:

- **Mudar modelo de embeddings**: Altere em `config.py`
- **Mudar modelo LLM**: Altere em `config.py`
- **Ajustar chunk size**: Altere em `config.py`
- **Adicionar mais serviços**: Crie em `services/`
- **Adicionar mais endpoints**: Adicione em `api/routes.py`
- **Mudar CORS**: Configure em `config.py`

## 📊 Arquitetura em Camadas

```
┌─────────────────────────────────────┐
│   FastAPI (main.py)                 │ ← Orquestração
├─────────────────────────────────────┤
│   Routes (api/routes.py)            │ ← Endpoints HTTP
├─────────────────────────────────────┤
│   Services                          │ ← Lógica de Negócio
│   ├── PDFService                    │
│   └── RAGService                    │
├─────────────────────────────────────┤
│   External Libraries                │ ← Dependências
│   ├── LangChain                     │
│   ├── PyPDF2                        │
│   ├── FAISS                         │
│   └── Groq                          │
└─────────────────────────────────────┘
```

## 🚀 Próximas Melhorias Possíveis

- 💾 Persistência de vector store em disco
- 📊 Banco de dados para histórico de perguntas
- 🔐 Autenticação e rate limiting
- 🎯 Múltiplos PDFs simultâneos
- 📈 Métricas e monitoramento
- 🔄 Fila de processamento com Celery
- 🌐 WebSocket para respostas em tempo real
