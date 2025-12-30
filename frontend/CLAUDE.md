# Frontend Guidelines - AI Chatbot

## Stack
- **Next.js 14**: App Router
- **React**: UI library
- **Tailwind CSS**: Styling
- **Chat UI**: Conversational interface

## Project Structure
```
frontend/
├── app/
│   ├── layout.tsx
│   ├── page.tsx           # Sign in
│   └── chat/              # Chat interface
│       └── page.tsx       # Main chat page
├── components/
│   ├── chat/
│   │   ├── ChatWindow.tsx
│   │   ├── MessageList.tsx
│   │   ├── MessageInput.tsx
│   │   └── typing-indicator.tsx
│   └── ui/
│       └── ...
├── lib/
│   ├── api.ts             # Chat API client
│   └── store.ts           # Auth state
└── types/
    └── index.ts
```

## Chat Interface Components
- `ChatWindow`: Main chat container
- `MessageList`: Scrollable message history
- `MessageInput`: Text input with send button
- `TypingIndicator`: Show when AI is thinking

## API Client
```typescript
interface ChatRequest {
  message: string;
  conversation_id?: string;
}

interface ChatResponse {
  response: string;
  conversation_id: string;
  actions?: Action[];
}

const chat = async (req: ChatRequest) => {
  const res = await api.post('/api/chat', req);
  return res.data;
}
```

## Running
```bash
cd frontend
npm run dev
```
