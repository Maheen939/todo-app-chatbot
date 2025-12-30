"""MCP Tool implementations for task management.

These tools are stateless - all state is stored in the database.
"""

import json
from typing import Any, Dict
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from ..models import Task


# Tool name to handler mapping
TOOL_HANDLERS: Dict[str, str] = {}


def tool(name: str, description: str, input_schema: Dict[str, Any]):
    """Decorator to register a tool handler."""
    def decorator(func):
        TOOL_HANDLERS[name] = func.__name__
        func._tool_name = name
        func._tool_description = description
        func._tool_schema = input_schema
        return func
    return decorator


@tool(
    name="get_tasks",
    description="Get the user's tasks with optional filtering by status",
    input_schema={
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
)
async def get_tasks(
    session: AsyncSession,
    user_id: str,
    status: str = "all",
    limit: int = 50
) -> Dict[str, Any]:
    """Get user's tasks with optional filtering."""
    query = select(Task).where(Task.user_id == user_id)

    if status == "pending":
        query = query.where(Task.completed == False)
    elif status == "completed":
        query = query.where(Task.completed == True)

    query = query.order_by(Task.created_at.desc()).limit(limit)
    tasks = await session.exec(query)
    task_list = tasks.all()

    return {
        "tasks": [
            {
                "id": t.id,
                "title": t.title,
                "description": t.description,
                "completed": t.completed,
                "created_at": t.created_at.isoformat() if t.created_at else None,
            }
            for t in task_list
        ],
        "total": len(task_list),
        "pending": sum(1 for t in task_list if not t.completed),
        "completed": sum(1 for t in task_list if t.completed),
    }


@tool(
    name="create_task",
    description="Create a new task with title and optional description",
    input_schema={
        "type": "object",
        "properties": {
            "title": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200,
                "description": "Task title (required)"
            },
            "description": {
                "type": "string",
                "maxLength": 1000,
                "description": "Task description (optional)"
            }
        },
        "required": ["title"]
    }
)
async def create_task(
    session: AsyncSession,
    user_id: str,
    title: str,
    description: str | None = None
) -> Dict[str, Any]:
    """Create a new task."""
    task = Task(
        user_id=user_id,
        title=title,
        description=description,
    )
    session.add(task)
    await session.commit()
    await session.refresh(task)

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": task.created_at.isoformat() if task.created_at else None,
        "message": f"Task '{title}' created successfully"
    }


@tool(
    name="update_task",
    description="Update an existing task's title or description",
    input_schema={
        "type": "object",
        "properties": {
            "task_id": {
                "type": "integer",
                "description": "ID of the task to update"
            },
            "title": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200,
                "description": "New task title (optional)"
            },
            "description": {
                "type": "string",
                "maxLength": 1000,
                "description": "New description (optional)"
            }
        },
        "required": ["task_id"]
    }
)
async def update_task(
    session: AsyncSession,
    user_id: str,
    task_id: int,
    title: str | None = None,
    description: str | None = None
) -> Dict[str, Any]:
    """Update an existing task."""
    task = await session.get(Task, task_id)

    if not task:
        return {"error": f"Task with ID {task_id} not found"}

    if task.user_id != user_id:
        return {"error": "Not authorized to update this task"}

    if title is not None:
        task.title = title
    if description is not None:
        task.description = description

    await session.commit()
    await session.refresh(task)

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "message": f"Task {task_id} updated successfully"
    }


@tool(
    name="delete_task",
    description="Delete a task by ID",
    input_schema={
        "type": "object",
        "properties": {
            "task_id": {
                "type": "integer",
                "description": "ID of the task to delete"
            }
        },
        "required": ["task_id"]
    }
)
async def delete_task(
    session: AsyncSession,
    user_id: str,
    task_id: int
) -> Dict[str, Any]:
    """Delete a task."""
    task = await session.get(Task, task_id)

    if not task:
        return {"error": f"Task with ID {task_id} not found"}

    if task.user_id != user_id:
        return {"error": "Not authorized to delete this task"}

    await session.delete(task)
    await session.commit()

    return {
        "success": True,
        "message": f"Task {task_id} deleted successfully"
    }


@tool(
    name="complete_task",
    description="Mark a task as complete",
    input_schema={
        "type": "object",
        "properties": {
            "task_id": {
                "type": "integer",
                "description": "ID of the task to mark complete"
            }
        },
        "required": ["task_id"]
    }
)
async def complete_task(
    session: AsyncSession,
    user_id: str,
    task_id: int
) -> Dict[str, Any]:
    """Mark a task as complete."""
    task = await session.get(Task, task_id)

    if not task:
        return {"error": f"Task with ID {task_id} not found"}

    if task.user_id != user_id:
        return {"error": "Not authorized to update this task"}

    task.completed = True
    await session.commit()
    await session.refresh(task)

    return {
        "id": task.id,
        "title": task.title,
        "completed": True,
        "message": f"Task {task_id} marked as complete"
    }


@tool(
    name="incomplete_task",
    description="Mark a task as incomplete (undo completion)",
    input_schema={
        "type": "object",
        "properties": {
            "task_id": {
                "type": "integer",
                "description": "ID of the task to mark incomplete"
            }
        },
        "required": ["task_id"]
    }
)
async def incomplete_task(
    session: AsyncSession,
    user_id: str,
    task_id: int
) -> Dict[str, Any]:
    """Mark a task as incomplete."""
    task = await session.get(Task, task_id)

    if not task:
        return {"error": f"Task with ID {task_id} not found"}

    if task.user_id != user_id:
        return {"error": "Not authorized to update this task"}

    task.completed = False
    await session.commit()
    await session.refresh(task)

    return {
        "id": task.id,
        "title": task.title,
        "completed": False,
        "message": f"Task {task_id} marked as incomplete"
    }
