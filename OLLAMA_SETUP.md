# Intelligent Study Assistant - Ollama Setup

## ✅ Switched to Ollama (Local LLM)

Your chatbot now uses **Ollama** with **llama3.2** for fast, local inference - no API keys needed!

## Configuration

- **Model**: llama3.2 (faster, smaller model)
- **Temperature**: 0.3 (optimized for speed)
- **Base URL**: http://localhost:11434

## Setup Instructions

### 1. Ensure Ollama is Running
Make sure Ollama is installed and running on your PC.

### 2. Pull the Model (if not already downloaded)
```bash
ollama pull llama3.2
```

### 3. Run the Application
```bash
streamlit run app.py
```

### 4. Access the Chatbot
Open: [http://localhost:8501](http://localhost:8501)

## Performance Optimizations

I've made the following changes for faster responses:
- ✅ Using **llama3.2** instead of llama3 (smaller, faster)
- ✅ Reduced temperature to **0.3** (faster inference)
- ✅ Keyword-based routing (no extra LLM call)
- ✅ Local inference (no network latency)

## Example Usage

### Fast Explanation
```
User: "Explain photosynthesis"
Bot: Quick, concise explanation
```

### Quick Summary
```
User: Upload PDF → "Summarize this"
Bot: Fast summary of key points
```

### Rapid Quiz Generation
```
User: "Quiz on Python"
Bot: Generates questions quickly
```

## Troubleshooting

### If Ollama is not running:
```bash
ollama serve
```

### If model is not found:
```bash
ollama pull llama3.2
```

### Check available models:
```bash
ollama list
```

## Files Modified

- [`requirements.txt`](file:///c:/chatbot/requirements.txt) - Switched to langchain-ollama
- [`agent_graph.py`](file:///c:/chatbot/agent_graph.py) - Updated to use ChatOllama with llama3.2
- [`app.py`](file:///c:/chatbot/app.py) - Removed API key requirement

## Benefits of Ollama

✅ **No API costs** - Completely free
✅ **Privacy** - All data stays local
✅ **Fast** - No network latency
✅ **Offline** - Works without internet
✅ **No rate limits** - Use as much as you want
