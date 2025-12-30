# Feature: AI Chatbot Interface

## Overview
Conversational interface for managing todos through natural language using MCP server architecture.

## User Stories

### US-1: Natural Language Task Creation
As a user, I can create tasks using natural language.

**Examples:**
- "Add a task to call mom tomorrow"
- "I need to buy groceries"
- "Remind me to submit the report by Friday"

**Acceptance Criteria:**
- Parse natural language for intent
- Extract task title and optional due date
- Create task with user context

### US-2: Conversational Task Listing
As a user, I can ask about my tasks conversationally.

**Examples:**
- "What do I have to do today?"
- "Show me my pending tasks"
- "How many tasks are completed?"

**Acceptance Criteria:**
- Interpret conversational queries
- Filter and sort results appropriately
- Return human-readable responses

### US-3: Task Updates via Chat
As a user, I can update tasks through conversation.

**Examples:**
- "Mark task 5 as done"
- "Change the title of task 3"
- "Add a description to my first task"

**Acceptance Criteria:**
- Identify task by ID or context
- Apply requested changes
- Confirm update in chat

### US-4: Conversational Deletion
As a user, I can delete tasks through chat.

**Examples:**
- "Delete task 7"
- "Remove all completed tasks"
- "I don't need task 2 anymore"

**Acceptance Criteria:**
- Parse deletion intent
- Execute deletion
- Provide confirmation

### US-5: Context-Aware Responses
As a user, I receive helpful, context-aware responses.

**Acceptance Criteria:**
- Acknowledge actions performed
- Provide task summaries when asked
- Handle errors gracefully
- Maintain conversation context

## Chat Flow
```
User Message → Parse Intent → Execute Action → Generate Response → User
```

## Conversation State
- Store in PostgreSQL (stateless server design)
- User ID from JWT for isolation
- Last N messages for context
