# Backend Guidelines - AI Chatbot

## Stack
- **FastAPI**: Web framework
- **MCP SDK**: Model Context Protocol server
- **OpenAI Agents SDK**: AI agent with tool calling
- **SQLModel**: ORM for PostgreSQL

## Project Structure
```
backend/
├── main.py                    # FastAPI app + MCP server
├── mcp_server/
│   ├── __init__.py
│   ├── server.py              # MCP server setup
│   └── tools.py               # Tool definitions
├── agents/
│   ├── __init__.py
│   └── chat_agent.py          # OpenAI agent with tools
├── models.py                  # SQLModel models
├── database.py                # Database connection
├── auth.py                    # JWT verification
└── routes/
    ├── __init__.py
    └── chat.py                # /api/chat endpoint
```

## MCP Server Implementation
```python
from mcp.server import Server
from mcp.types import Tool

# Create MCP server
app = Server("todo-mcp")

@app.list_tools()
async def list_tools():
    return [
        Tool(
            name="get_tasks",
            description="Get user's tasks",
            inputSchema={...}
        ),
        # ... other tools
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    # Route to tool handler - stateless!
    result = await route_to_tool(name, arguments)
    return result
```

## Chat Endpoint
```python
@app.post("/api/chat")
async def chat(request: ChatRequest, user=Depends(get_current_user)):
    # Stateless - all state from DB
    messages = load_conversation(request.conversation_id, user.id)
    messages.append({"role": "user", "content": request.message})

    # Call OpenAI agent with tools
    response = await agent.run(messages)

    # Save to database
    save_messages(request.conversation_id, messages)

    return ChatResponse(response=response)
```

## Database State (Stateless Design)
- All conversation state in PostgreSQL
- No in-memory sessions
- Each request independent

## Running
```bash
cd backend
uvicorn main:app --reload --port 8000
```
