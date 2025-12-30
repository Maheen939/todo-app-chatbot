# Todo App - AI Chatbot (Phase III)

**The Evolution of Todo** - From CLI to Distributed Cloud-Native AI Systems

## Project Overview
Phase III transforms the web application into an AI-powered conversational interface using MCP (Model Context Protocol).

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14, React, Tailwind CSS, Chat UI |
| Backend | FastAPI with OpenAI Agents SDK |
| MCP Server | Official MCP SDK Python |
| Database | Neon PostgreSQL (stateless chat state) |
| AI | OpenAI GPT-4o with function calling |

## Features

### AI Chatbot
- Conversational interface for task management
- Natural language understanding
- Context-aware responses

### MCP Tools
MCP (Model Context Protocol) server exposes these tools:
1. `get_tasks` - List user's tasks
2. `create_task` - Create new task
3. `update_task` - Update task details
4. `delete_task` - Delete a task
5. `complete_task` - Mark task complete
6. `incomplete_task` - Mark task incomplete

### Stateless Design
- No in-memory session state
- All conversation history stored in PostgreSQL
- Each request independent and reproducible
- Horizontal scaling supported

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

## Project Structure

```
todo-app-chatbot/
├── .spec-kit/
│   └── config.yaml              # Spec-Kit configuration
├── specs/
│   ├── overview.md              # Project overview
│   ├── features/
│   │   └── ai-chatbot.md        # Chatbot features
│   ├── mcp-tools/
│   │   └── server.md            # MCP tool definitions
│   ├── api/
│   │   └── chat-endpoint.md     # Chat API spec
│   └── database/
│       └── schema.md            # Database schema
├── specs-history/               # Audit trail
├── frontend/                    # Next.js application
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx             # Sign in
│   │   └── chat/
│   │       └── page.tsx         # Chat interface
│   ├── components/
│   │   └── chat/
│   │       ├── MessageList.tsx
│   │       └── MessageInput.tsx
│   └── lib/
│       ├── api.ts               # Chat API client
│       └── store.ts             # Auth state
└── backend/                     # FastAPI application
    ├── main.py                  # App entry point
    ├── models.py                # SQLModel models
    ├── database.py              # Database connection
    ├── auth.py                  # JWT verification
    ├── agents/
    │   └── chat_agent.py        # OpenAI agent
    ├── mcp_server/
    │   ├── server.py            # MCP server
    │   └── tools.py             # MCP tool implementations
    └── routes/
        └── chat.py              # /api/chat endpoint
```

## Setup Instructions

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your values

# Start the server
uvicorn main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local

# Start development server
npm run dev
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:password@ep-xxx.region.neon.tech/dbname?sslmode=require
JWT_SECRET=your-256-bit-secret-key
OPENAI_API_KEY=sk-your-openai-api-key
APP_HOST=0.0.0.0
APP_PORT=8000
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## API Endpoint

### POST /api/chat
Stateless chat endpoint for AI-powered conversation.

**Request:**
```json
{
  "message": "What do I need to do today?",
  "conversation_id": "conv_abc123"  // Optional
}
```

**Response:**
```json
{
  "response": "You have 3 pending tasks...",
  "conversation_id": "conv_abc123",
  "actions": [...]
}
```

## Database Schema

### conversations
Store conversation sessions (stateless design).

| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Conversation ID |
| user_id | string | Owner |
| created_at | timestamp | Creation time |
| updated_at | timestamp | Last activity |

### messages
Store chat messages for context.

| Column | Type | Description |
|--------|------|-------------|
| id | UUID | Message ID |
| conversation_id | UUID | FK → conversations |
| role | string | 'user' or 'assistant' |
| content | text | Message content |
| created_at | timestamp | Message time |

## Development Workflow

This project follows spec-driven development:

1. **Write Spec**: Create detailed specifications in `/specs`
2. **Generate Plan**: Create implementation plan
3. **Break Tasks**: Divide into atomic tasks
4. **Implement**: Use Claude Code to generate code
5. **Audit Trail**: Store all specs in `/specs-history`

## License

MIT
