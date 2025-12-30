"""FastAPI application entry point with MCP server."""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import create_db_and_tables, engine
from models import SQLModel
from routes.chat import router as chat_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="Todo App Chatbot API",
    description="AI-powered chatbot for todo management with MCP tools",
    version="3.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.get("/")
async def root():
    return {
        "status": "healthy",
        "message": "Todo App Chatbot API is running",
        "version": "3.0.0",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/mcp/tools")
async def list_mcp_tools():
    return {
        "tools": [
            {"name": "get_tasks", "description": "Get user's tasks"},
            {"name": "create_task", "description": "Create a new task"},
            {"name": "update_task", "description": "Update a task"},
            {"name": "delete_task", "description": "Delete a task"},
            {"name": "complete_task", "description": "Mark complete"},
            {"name": "incomplete_task", "description": "Mark incomplete"},
        ]
    }


if __name__ == "__main__":
    import uvicorn
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.getenv("APP_PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0", port=port)
