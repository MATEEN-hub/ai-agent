# 🤖 AI Agent with LangChain & Groq

An intelligent AI agent that thinks, searches the web, reads Wikipedia, and does math — all by itself!

## 🧠 How It Works

```
User asks a question
       ↓
Agent THINKS about what tools to use
       ↓
Agent ACTS — searches web / wikipedia / calculates
       ↓
Agent OBSERVES the results
       ↓
Agent gives a final answer
```

## 🛠️ Tools the Agent Has

| Tool | What it does |
|---|---|
| Web Search | Finds latest news and real-time info |
| Wikipedia | Gets detailed explanations |
| Calculator | Does math calculations |

## 🚀 Tech Stack

- **Python** — core language
- **LangChain** — agent orchestration
- **Groq** — super fast free LLaMA3 LLM
- **Serper** — Google search API
- **FastAPI** — REST API

## ⚡ Quickstart

### 1. Clone & Install
```bash
git clone https://github.com/MATEEN-hub/ai-agent.git
cd ai-agent
pip install -r requirements.txt
```

### 2. Add API Keys
Create a `.env` file:
```
SERPER_API_KEY=your_serper_key
GROQ_API_KEY=your_groq_key
```

### 3. Run
```bash
uvicorn app.main:app --reload
```

### 4. Try it at http://localhost:8000/docs

## 📡 Example Questions

```json
{"question": "What are the latest AI news today?"}
{"question": "Who is the CEO of OpenAI?"}
{"question": "What is 15% of 2500?"}
{"question": "Explain what LangChain is"}
```

## 📄 License
MIT
