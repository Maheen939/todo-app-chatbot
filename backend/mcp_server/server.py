"""MCP Server implementation using Official MCP SDK."""

from typing import Any, Dict
from mcp.server import Server
from mcp.types import Tool, TextContent

from .tools import TOOL_HANDLERS
from .tools import get_tasks, create_task, update_task, delete_task, complete_task, incomplete_task
from sqlmodel.ext.asyncio.session import AsyncSession

# Tool definitions for MCP
MCP_TOOLS = [
    Tool(
        name="get_tasks",
        description="Get the user's tasks with optional filtering by status",
        inputSchema={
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
    ),
    Tool(
        name="create_task",
        description="Create a new task with title and optional description",
        inputSchema={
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
    ),
    Tool(
        name="update_task",
        description="Update an existing task's title or description",
        inputSchema={
            "type": "object",
            "properties": {
                "task_id": {"type": "integer"},
                "title": {"type": "string", "minLength": 1, "maxLength": 200},
                "description": {"type": "string", "maxLength": 1000}
            },
            "required": ["task_id"]
        }
    ),
    Tool(
        name="delete_task",
        description="Delete a task by ID",
        inputSchema={
            "type": "object",
            "properties": {
                "task_id": {"type": "integer"}
            },
            "required": ["task_id"]
        }
    ),
    Tool(
        name="complete_task",
        description="Mark a task as complete",
        inputSchema={
            "type": "object",
            "properties": {
                "task_id": {"type": "integer"}
            },
            "required": ["task_id"]
        }
    ),
    Tool(
        name="incomplete_task",
        description="Mark a task as incomplete",
        inputSchema={
            "type": "object",
            "properties": {
                "task_id": {"type": "integer"}
            },
            "required": ["task_id"]
        }
    ),
]


# Tool name to function mapping
TOOL_FUNCTIONS = {
    "get_tasks": get_tasks,
    "create_task": create_task,
    "update_task": update_task,
    "delete_task": delete_task,
    "complete_task": complete_task,
    "incomplete_task": incomplete_task,
}


def create_mcp_server():
    """Create and configure the MCP server."""
    app = Server("todo-mcp")

    @app.list_tools()
    async def list_tools():
        """List available MCP tools."""
        return MCP_TOOLS

    @app.call_tool()
    async def call_tool(name: str, arguments: Dict[str, Any]):
        """Handle tool calls from AI agents.

        This is stateless - all state is stored in the database.
        The session must be passed in arguments for database operations.
        """
        if name not in TOOL_FUNCTIONS:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]

        func = TOOL_FUNCTIONS[name]
        user_id = arguments.pop("_user_id", None)
        session = arguments.pop("_session", None)

        if user_id is None:
            return [TextContent(type="text", text="Error: User ID required")]

        try:
            # Call the tool function
            result = await func(session=session, user_id=user_id, **arguments)

            # Format result as text
            if isinstance(result, dict) and "error" in result:
                return [TextContent(type="text", text=result["error"])]

            result_text = json.dumps(result, indent=2)
            return [TextContent(type="text", text=result_text)]

        except Exception as e:
            return [TextContent(type="text", text=f"Error: {str(e)}")]

    return app


import json
