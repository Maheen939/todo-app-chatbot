# Todo App - AI Chatbot (Phase III)

## Project Overview
Phase III of "The Evolution of Todo" project. Adds AI-powered conversational interface using MCP (Model Context Protocol).

## Tech Stack
- **Frontend**: Next.js 14, React, Tailwind CSS, Chat UI
- **Backend**: FastAPI with OpenAI Agents SDK
- **MCP Server**: Official MCP SDK Python
- **Database**: Neon PostgreSQL (stateless chat state)
- **AI**: OpenAI GPT-4o with function calling

## Features
- [x] Conversational interface for task management
- [x] MCP server exposing task tools
- [x] Stateless chat endpoint
- [x] Conversation history in database
- [x] Natural language task commands

## MCP Tools Exposed
1. `get_tasks` - List user's tasks
2. `create_task` - Create new task
3. `update_task` - Update task details
4. `delete_task` - Delete a task
5. `complete_task` - Mark task complete
6. `incomplete_task` - Mark task incomplete

## Architecture
```
Frontend (Chat UI)
    ↓
FastAPI (/api/chat)
    ↓
OpenAI Agent (uses tools)
    ↓
MCP Server (stateless tools)
    ↓
PostgreSQL (state)
```

## Development Workflow
1. Read spec: `@specs/features/ai-chatbot.md`
2. Implement: Use Claude Code with specs
3. Reference MCP tools: `@specs/mcp-tools/`
