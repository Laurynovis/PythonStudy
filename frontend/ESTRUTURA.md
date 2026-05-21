# Estrutura do Frontend Streamlit

## 📁 Organização dos Arquivos

```
frontend/
├── app.py                 # 🎯 Arquivo principal (ponto de entrada)
├── config.py              # ⚙️  Configurações centralizadas
├── api_client.py          # 🔌 Cliente HTTP para comunicação com API
├── ui_components.py       # 🎨 Componentes reutilizáveis da interface
├── requirements.txt       # 📦 Dependências
└── .env                   # 🔐 Variáveis de ambiente
```

## 🎯 Responsabilidades de Cada Arquivo

### `app.py`
- Arquivo principal da aplicação
- Orquestra os componentes
- Gerencia o fluxo da aplicação
- Bem limpo e fácil de entender

### `config.py`
- Centraliza todas as configurações
- URLs da API
- Constantes da aplicação
- Fácil de manter e modificar

### `api_client.py`
- Comunica com o backend FastAPI
- Tratamento robusto de erros
- Timeouts configuráveis
- Retorna tuplas (sucesso, mensagem)

### `ui_components.py`
- Componentes reutilizáveis da interface
- Cada função tem responsabilidade única
- Código mais legível e testável
- Facilita mudanças no design

## 🚀 Como Usar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na pasta `frontend/`:

```env
API_URL=http://localhost:8080
```

### 3. Executar a Aplicação

```bash
streamlit run app.py
```

A aplicação abrirá em `http://localhost:8501`

## ✨ Melhorias Implementadas

✅ **Separação de Responsabilidades**: Cada módulo tem seu próprio propósito
✅ **Configuração Centralizada**: Fácil mudar URLs e constantes
✅ **Tratamento de Erros**: Mensagens claras para o usuário
✅ **Componentes Reutilizáveis**: Código DRY (Don't Repeat Yourself)
✅ **Interface Melhorada**: Mais intuitiva e profissional
✅ **Validação de Estado**: Desabilita chat sem PDF
✅ **Timeouts**: Evita travamentos
✅ **Documentação**: Docstrings em todas as funções
✅ **Emojis**: Interface mais amigável
✅ **Layout Flexível**: Adaptável a diferentes tamanhos de tela

## 📋 Fluxo da Aplicação

```
1. Usuário abre a aplicação
   ↓
2. Sidebar: Upload de PDF
   ↓
3. Clique em "Processar PDF"
   → API Client envia para backend
   → Backend processa e indexa
   ↓
4. Chat habilitado (PDF carregado)
   ↓
5. Usuário digita pergunta
   → API Client envia pergunta
   → Backend retorna resposta RAG
   ↓
6. Resposta exibida no chat
   ↓
7. Histórico mantido em session_state
```

## 🔧 Personalizações

Você pode facilmente:

- **Mudar cores**: Adicione `st.set_page_config(..., theme=...)`
- **Adicionar features**: Crie novas funções em `ui_components.py`
- **Mudar URLs**: Altere em `config.py`
- **Ajustar timeouts**: Modifique em `config.py`

## 🐛 Bugs Corrigidos do Código Original

1. ❌ **Duplicação de `st.success()`**: Linha 25 tinha dois `st.success()` seguidos
2. ❌ **Falta de tratamento de erros**: Agora trata timeouts e conexões recusadas
3. ❌ **URLs hardcoded**: Agora em `config.py`
4. ❌ **Lógica misturada**: Cada componente tem responsabilidade única
5. ❌ **Falta de estado**: Melhor gerenciamento de `session_state`
6. ❌ **Sem validação**: Chat desabilitado sem PDF processado

## 📚 Próximas Melhorias Possíveis

- 🔄 Cache de requisições (evitar chamadas duplicadas)
- 💾 Persistência de histórico em banco de dados
- 🎨 Tema customizável
- 📊 Métricas de uso
- 🔍 Busca no histórico
- 🌙 Modo escuro/claro
- 📱 Responsivo para mobile
- ♿ Acessibilidade melhorada
