# Todo App - AI Chatbot (Phase III)

## Project Overview
Phase III of "The Evolution of Todo" - AI-powered conversational interface using MCP (Model Context Protocol).

## Spec-Kit Structure
```
/specs/
├── overview.md          # Project overview
├── features/
│   └── ai-chatbot.md    # Chatbot features
├── mcp-tools/
│   └── server.md        # MCP tool definitions
├── api/
│   └── chat-endpoint.md # Chat API spec
└── database/
    └── schema.md        # Database schema
```

## Architecture
```
Frontend (Chat UI)
    ↓ HTTP POST /api/chat
FastAPI (Stateless)
    ↓ OpenAI Agents SDK
AI Agent with Tools
    ↓ MCP Protocol
MCP Server (Tools)
    ↓ SQLModel
PostgreSQL (State)
```

## Key Technologies
- **MCP SDK**: Official Model Context Protocol Python SDK
- **OpenAI Agents SDK**: For AI agent with tool calling
- **Stateless Design**: All state in database

## Commands
- Backend: `cd backend && uvicorn main:app --reload --port 8000`
- Frontend: `cd frontend && npm run dev`
