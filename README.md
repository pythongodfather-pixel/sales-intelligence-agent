# Sales Intelligence Agent 🤖

An AI-powered sales analysis agent built with LangChain, FastAPI, and MongoDB. The agent answers natural language questions about sales data by deciding which tool to use and querying the database accordingly.

## Features
- Natural language Q&A over sales data
- Conversation memory (remembers context across questions)
- Multiple tools: sales summary, order status, product analysis
- RESTful API built with FastAPI
- Powered by a local LLM (Ollama)

## Tech Stack
- **FastAPI** — REST API
- **LangChain** — Agent orchestration
- **MongoDB** — Database
- **Ollama** — Local LLM

## Installation
```bash
pip install -r requirements.txt
```

## Run
```bash
uvicorn Main:app --reload
```

## API Endpoints
- `POST /agent` — Ask a question about sales data
- `DELETE /reset` — Clear conversation memory

## Example Questions
"sale summery"

## Project Structure
```
├── Main.py          # FastAPI app
├── agent.py          # LangChain agent + tools
├── database.py       # MongoDB queries
├── Createdb.py        # Sample data generator
└── requirements.txt
```