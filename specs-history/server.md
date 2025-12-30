# MCP Tools Specification

## Overview
MCP (Model Context Protocol) server exposing task management tools for AI agents.

## Tool Definitions

### Tool: get_tasks
Get the user's tasks with optional filtering.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "enum": ["all", "pending", "completed"],
      "default": "all"
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 100,
      "default": 50
    }
  }
}
```

**Returns:** List of task objects

### Tool: create_task
Create a new task.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "title": {
      "type": "string",
      "minLength": 1,
      "maxLength": 200
    },
    "description": {
      "type": "string",
      "maxLength": 1000
    }
  },
  "required": ["title"]
}
```

**Returns:** Created task object

### Tool: update_task
Update an existing task.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer"
    },
    "title": {
      "type": "string",
      "minLength": 1,
      "maxLength": 200
    },
    "description": {
      "type": "string",
      "maxLength": 1000
    }
  },
  "required": ["task_id"]
}
```

**Returns:** Updated task object

### Tool: delete_task
Delete a task.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer"
    }
  },
  "required": ["task_id"]
}
```

**Returns:** Success confirmation

### Tool: complete_task
Mark a task as complete.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer"
    }
  },
  "required": ["task_id"]
}
```

**Returns:** Updated task object

### Tool: incomplete_task
Mark a task as incomplete.

**Parameters:**
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer"
    }
  },
  "required": ["task_id"]
}
```

**Returns:** Updated task object

## MCP Server Implementation

```python
from mcp.server import Server
from mcp.types import Tool as MCPTool

app = Server("todo-mcp")

@app.list_tools()
async def list_tools():
    return [
        MCPTool(
            name="get_tasks",
            description="Get user's tasks",
            inputSchema={...}
        ),
        # ... other tools
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    # Route to appropriate handler
    # All operations are stateless - use database for state
```

## Tool Calling Flow
```
OpenAI Agent decides tool → Call MCP tool → Stateless handler → Database → Response
```
