"""
AI Agent REST API
FastAPI endpoints for interacting with the AI Agent
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.agent import AIAgent

app = FastAPI(
    title="AI Agent",
    description="An intelligent agent that can search the web, use Wikipedia, and do math!",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create agent once at startup
agent = AIAgent()


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    question: str
    answer: str
    status: str


@app.get("/")
def root():
    return {"message": "AI Agent is running! Go to /docs to try it."}


@app.post("/ask", response_model=QueryResponse)
def ask_agent(request: QueryRequest):
    """Ask the AI agent anything — it will search, calculate, or explain."""
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    result = agent.run(request.question)
    return QueryResponse(
        question=request.question,
        answer=result["answer"],
        status=result["status"],
    )


@app.get("/health")
def health():
    return {"status": "ok", "agent": "ready"}
