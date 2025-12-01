# Intelligent Study Assistant Chatbot

## Objective
Develop a study assistant chatbot that can explain academic concepts, generate quiz questions, and summarize notes using LLM APIs and agentic orchestration.

## Architecture
The application is built using:
- **Frontend**: Streamlit (Python)
- **Backend**: LangGraph (Agent Orchestration)
- **LLM**: Ollama with llama3.2 (Local inference)
- **PDF Processing**: `pypdf`

### Agent Workflow
1. **Router Node**: Analyzes user input to determine intent (Explain, Summarize, Quiz, Chat).
2. **Specialized Nodes**:
    - **Explanation Node**: Provides detailed explanations.
    - **Summarization Node**: Summarizes text or uploaded PDF context.
    - **Quiz Node**: Generates practice questions.
3. **State Management**: Maintains chat history and uploaded document context.

## Setup Instructions
1. Ensure Ollama is installed and running on your PC.
2. Pull the llama3.2 model (if not already downloaded):
   ```bash
   ollama pull llama3.2
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python -m streamlit run app.py
   ```
5. Access the chatbot at: [http://localhost:8501](http://localhost:8501)

## Features
- **Multi-Agent Routing**: Automatically detects if you want an explanation, summary, or quiz.
- **PDF Support**: Upload PDF notes and ask questions based on them.
- **Interactive Chat**: Conversational interface with history.
- **Local LLM**: No API keys needed - completely private and offline.

## Example Use Cases
- **Explanation**: "Explain the theory of relativity."
- **Summarization**: Upload a history chapter PDF and ask "Summarize the key events."
- **Quiz**: "Create a quiz on photosynthesis."

## Benefits of Using Ollama
- ✅ **No API costs** - Completely free
- ✅ **Privacy** - All data stays local
- ✅ **Fast** - No network latency
- ✅ **Offline** - Works without internet
- ✅ **No rate limits** - Use as much as you want