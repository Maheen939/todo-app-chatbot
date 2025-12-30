# Chat API Endpoint

## Endpoint: POST /api/chat

Stateless chat endpoint that accepts user messages and returns AI responses.

## Authentication
All requests require JWT token:
```
Authorization: Bearer <token>
```

## Request Body

```json
{
  "message": "What do I need to do today?",
  "conversation_id": "conv_abc123"  // Optional, creates new if not provided
}
```

## Response

```json
{
  "response": "You have 3 pending tasks:\n1. Call mom\n2. Buy groceries\n3. Submit report",
  "conversation_id": "conv_abc123",
  "actions": [
    {
      "type": "task_list",
      "count": 3,
      "tasks": [...]
    }
  ]
}
```

## Error Responses

### 401 Unauthorized
```json
{
  "detail": "Not authenticated"
}
```

### 429 Rate Limited
```json
{
  "detail": "Rate limit exceeded. Please try again."
}
```

## Stateless Design
- No in-memory session state
- Conversation history stored in database
- Each request independent and reproducible
- Horizontal scaling supported

## Conversation State Schema
```sql
CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE messages (
    id UUID PRIMARY KEY,
    conversation_id UUID REFERENCES conversations(id),
    role VARCHAR(20) NOT NULL,  -- 'user' or 'assistant'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
```
