"""OpenAI Agent with MCP tools for chat."""

import os
from typing import Dict, Any, List
from openai import OpenAI
from pydantic import BaseModel

# OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


class AgentMessage(BaseModel):
    """Chat message format."""
    role: str  # 'user' or 'assistant'
    content: str


class ChatAgent:
    """OpenAI Agent that uses MCP tools for task management."""

    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.system_prompt = """You are a helpful todo assistant. You help users manage their tasks through natural language.

You have access to tools that can:
- List tasks (get_tasks)
- Create tasks (create_task)
- Update tasks (update_task)
- Delete tasks (delete_task)
- Mark tasks complete/incomplete (complete_task, incomplete_task)

Always be helpful and conversational. When users ask about their tasks, provide clear summaries.
When they want to add, update, or delete tasks, use the appropriate tools.

Format your responses to be easy to read. Use bullet points and numbering when appropriate.

You don't need to mention that you're using tools - just help the user accomplish their goals."""

    async def run(self, messages: List[Dict[str, str]]) -> str:
        """Run the agent with the given messages.

        Args:
            messages: List of message dicts with 'role' and 'content'

        Returns:
            The agent's response text
        """
        # Build messages for API
        api_messages = [{"role": "system", "content": self.system_prompt}]

        # Track if we've already called tools in this turn
        tools_called = False
        tool_outputs = []

        for msg in messages:
            if msg["role"] == "tool":
                # This is a tool output - add as assistant with tool_calls
                if not tools_called and tool_outputs:
                    api_messages.append({
                        "role": "assistant",
                        "content": "",
                        "tool_calls": tool_outputs
                    })
                    tools_called = True
                # Add tool result as a tool result message
                api_messages.append({
                    "role": "tool",
                    "content": str(msg["content"]),
                    "tool_call_id": msg.get("tool_call_id", "")
                })
            else:
                api_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })

        # If this is a fresh message (no tool context), we need to:
        # 1. First call to get tool suggestions
        # 2. Execute tools
        # 3. Second call to get final response

        # For simplicity, we'll do a two-step approach:
        # First, check if the user wants to do something with tasks
        user_message = messages[-1]["content"] if messages else ""

        # Call OpenAI to see if tools are needed
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=api_messages,
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "get_tasks",
                        "description": "Get the user's tasks with optional filtering",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "status": {
                                    "type": "string",
                                    "enum": ["all", "pending", "completed"]
                                },
                                "limit": {"type": "integer", "default": 50}
                            }
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "create_task",
                        "description": "Create a new task",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string"},
                                "description": {"type": "string"}
                            },
                            "required": ["title"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "update_task",
                        "description": "Update an existing task",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "integer"},
                                "title": {"type": "string"},
                                "description": {"type": "string"}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "delete_task",
                        "description": "Delete a task",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "integer"}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "complete_task",
                        "description": "Mark a task as complete",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "integer"}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "incomplete_task",
                        "description": "Mark a task as incomplete",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "task_id": {"type": "integer"}
                            },
                            "required": ["task_id"]
                        }
                    }
                },
            ],
            tool_choice="auto"
        )

        # Process response
        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls

        if tool_calls:
            # Execute tools and get results
            tool_results = []
            for call in tool_calls:
                tool_results.append({
                    "tool_call_id": call.id,
                    "role": "assistant",
                    "content": "",  # Will be filled by tool execution
                    "tool_calls": [{
                        "id": call.id,
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments
                        }
                    }]
                })

            # Return the tool calls info so the caller can execute them
            # This is returned as a special format for the chat endpoint to handle
            return {
                "needs_tools": True,
                "tool_calls": [
                    {
                        "id": call.id,
                        "name": call.function.name,
                        "arguments": call.function.arguments
                    }
                    for call in tool_calls
                ]
            }

        # No tools needed, return the response
        return response_message.content or "I couldn't find a response."


def create_chat_agent() -> ChatAgent:
    """Create a new chat agent instance."""
    return ChatAgent()
