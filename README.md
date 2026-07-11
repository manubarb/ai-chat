# 🤖 AI Chat

Um chat simples desenvolvido com **Streamlit** que utiliza o **Google Gemini** para gerar respostas em tempo real.

## 📋 Pré-requisitos

- Python
- Streamlit
- OpenAI

## 🚀 Instalação

### 1. Clone este repositório

```bash
git clone https://github.com/manubarb/ai-chat.git
cd ai-chat
```

### 2. Instale as dependências

```bash
pip install streamlit openai
```

### 3. Configure sua chave de API

Crie o arquivo:

```text
.streamlit/secrets.toml
```

Adicione sua chave da API:

```toml
OPENAI_API_KEY = "sua-chave-da-api-aqui"
```

## 💻 Como usar

Execute a aplicação:

```bash
streamlit run main.py
```

## ✨ Funcionalidades

- Interface intuitiva desenvolvida com Streamlit.
- Respostas em tempo real.
- Indicador de carregamento enquanto a resposta é gerada.
- Gerencia o histórico da conversa utilizando `st.session_state`.

## ⚙️ Configuração

Configuração padrão da aplicação:

- **Endpoint da API:**
  ```
  https://generativelanguage.googleapis.com/v1beta/
  ```

- **Modelo:**
  ```
  gemini-3.5-flash
  ```

> Você pode alterar o modelo para qualquer outro compatível.

## 🔒 Segurança

A chave da API é armazenada utilizando o gerenciamento de **Secrets** do Streamlit.

## 📄 Licença

Este projeto está disponível para fins de estudo e aprendizado.
