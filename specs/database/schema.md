# Database Schema (Phase III)

## Additional Tables for Chatbot

### conversations
Store conversation sessions (stateless design).

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Conversation ID |
| user_id | string | NOT NULL | Owner of conversation |
| created_at | timestamp | DEFAULT NOW() | Creation time |
| updated_at | timestamp | DEFAULT NOW() | Last activity |

### messages
Store chat messages for context.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Message ID |
| conversation_id | UUID | FK → conversations.id | Parent conversation |
| role | string | NOT NULL | 'user' or 'assistant' |
| content | text | NOT NULL | Message content |
| created_at | timestamp | DEFAULT NOW() | Message time |

### tasks (from Phase II)
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | integer | PRIMARY KEY | Task ID |
| user_id | string | FK → users.id | Owner |
| title | string | NOT NULL | Task title |
| description | text | NULL | Details |
| completed | boolean | DEFAULT false | Status |
| created_at | timestamp | DEFAULT NOW() | Creation |
| updated_at | timestamp | DEFAULT NOW() | Update time |

## Indexes
- `idx_conversations_user_id` - Filter by user
- `idx_messages_conversation_id` - Get conversation history
- `idx_tasks_user_id` - Filter by user

## Relationships
```
users (1) ----< (N) conversations
users (1) ----< (N) tasks
conversations (1) ----< (N) messages
```
