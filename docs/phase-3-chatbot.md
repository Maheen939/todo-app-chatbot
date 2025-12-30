---
sidebar_position: 4
title: Phase 3: AI Chatbot
---

# Phase 3: AI Chatbot with MCP

The evolution continues with an AI-powered conversational interface using the Model Context Protocol (MCP).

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

- **MCP SDK** - Official Model Context Protocol Python SDK
- **OpenAI Agents SDK** - AI agent with tool calling
- **Stateless Design** - All state in database
- **Natural Language** - Conversational interface

## MCP Tools

The chatbot provides the following tools via MCP:

| Tool | Description |
|------|-------------|
| `get_tasks` | Retrieve user's tasks |
| `create_task` | Create a new task |
| `update_task` | Update task status |
| `delete_task` | Remove a task |

## Chat Interface

### Natural Language Commands

```
User: "Add buy groceries"
Bot: "Added task #1: 'buy groceries'"

User: "What do I need to do?"
Bot: "You have 1 task(s):
      [ ] #1: buy groceries"

User: "Complete task 1"
Bot: "Done! Marked #1 as complete. [x]"

User: "Delete task 1"
Bot: "Deleted #1 'buy groceries'."
```

### Supported Phrases

**Adding Tasks:**
- "Add buy groceries"
- "Create a new task: finish homework"
- "New task: call mom"

**Listing Tasks:**
- "What do I need to do?"
- "List tasks"
- "Show my tasks"
- "Show pending tasks"
- "Show completed tasks"

**Completing Tasks:**
- "Complete task 1"
- "Mark task 1 as done"
- "Done with task 1"

**Undoing Tasks:**
- "Undo task 1"
- "Mark task 1 as incomplete"

**Deleting Tasks:**
- "Delete task 1"
- "Remove task 1"

## Backend Structure

```
backend/
├── main.py              # FastAPI app + MCP server
├── mcp_server/
│   ├── server.py        # MCP server setup
│   └── tools.py         # Tool definitions
├── agents/
│   ├── chat_agent.py    # OpenAI agent with tools
│   └── __init__.py
├── routes/
│   └── chat.py          # /api/chat endpoint
├── models.py            # SQLModel models
├── database.py          # Database connection
└── auth.py              # JWT verification
```

## Chat Endpoint

```python
from fastapi import APIRouter, Request
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    actions: Optional[list[dict]] = None

@router.post("/chat", response_model=ChatResponse)
async def chat(request: Request, chat_request: ChatRequest):
    # Get user from JWT token
    user = get_user_from_request(request)
    user_id = user.sub

    # Load conversation history from database
    conversation = get_or_create_conversation(
        chat_request.conversation_id, user_id
    )

    # Save user message
    save_message(conversation.id, "user", chat_request.message)

    # Process message and generate response
    response_text, actions = process_message(
        chat_request.message, user_id
    )

    # Save assistant response
    save_message(conversation.id, "assistant", response_text)

    return ChatResponse(
        response=response_text,
        conversation_id=conversation.id,
        actions=actions
    )
```

## Running Phase 3

```bash
# Backend (port 8003 to avoid conflicts)
cd backend
python main.py 8003

# Frontend
cd frontend
npm run dev
```

Access the chatbot at: http://localhost:3000/chat

## Stateless Design

All conversation state is stored in the database:

```python
class Conversation(SQLModel, table=True):
    id: Optional[str] = Field(default=None, primary_key=True)
    user_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: str = Field(foreign_key="conversation.id")
    role: str  # "user" or "assistant"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

## Demo Mode

For demonstration purposes, the system includes:
- **SQLite fallback** - No PostgreSQL required
- **Demo user** - Works without authentication
- **Demo JWT** - Accepts simple token strings

## Key Takeaways

Phase 3 demonstrates:
- AI integration with tool calling
- Model Context Protocol (MCP)
- Stateless API design
- Natural language processing
- Conversational UI patterns
