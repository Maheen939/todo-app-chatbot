---
sidebar_position: 1
title: Introduction
---

import { Card, CardGrid } from '@site/src/components/Card';

# The Evolution of Todo

A progressive software development journey from a simple CLI to an AI-powered conversational interface.

<div className="phase-badge phase-1">Phase 1: CLI</div>
<div className="phase-badge phase-2">Phase 2: Full-Stack</div>
<div className="phase-badge phase-3">Phase 3: AI Chatbot</div>

## Project Overview

This project demonstrates the evolution of a todo application through three distinct phases, each adding complexity and capabilities.

<CardGrid>
  <Card title="Phase 1: CLI" icon="terminal">
    A simple in-memory Python CLI todo application with basic CRUD operations.
    - Add, list, complete, delete tasks
    - Data stored in-memory
    - Simple command-line interface
  </Card>
  <Card title="Phase 2: Full-Stack" icon="globe">
    A full-stack web application with authentication and database persistence.
    - Next.js frontend with Better Auth
    - FastAPI backend with JWT verification
    - Neon PostgreSQL database
  </Card>
  <Card title="Phase 3: AI Chatbot" icon="bot">
    An AI-powered conversational interface using MCP (Model Context Protocol).
    - Natural language task management
    - OpenAI Agents SDK integration
    - Stateless chat endpoint
  </Card>
</CardGrid>

## Tech Stack

### Backend
- **Python 3.11+**
- **FastAPI** - Modern web framework
- **SQLModel** - ORM for database operations
- **PyJWT** - JWT authentication
- **SQLite** - Database (demo mode)

### Frontend
- **Next.js 14** - React framework with App Router
- **React 18** - UI library
- **Tailwind CSS** - Styling
- **Better Auth** - Authentication

### AI & Tools
- **MCP SDK** - Model Context Protocol server
- **OpenAI Agents SDK** - AI agent with tool calling

## Quick Start

### Phase 1: CLI
```bash
cd phase1-cli
python todo.py
```

### Phase 2: Full-Stack
```bash
# Backend
cd backend
uvicorn main:app --reload

# Frontend
cd frontend
npm run dev
```

### Phase 3: AI Chatbot
```bash
# Backend (port 8003)
cd backend
python main.py 8003

# Frontend
cd frontend
npm run dev
```

## Project Structure

```
todo-app-chatbot/
├── backend/           # FastAPI backend
│   ├── main.py       # Application entry point
│   ├── routes/       # API endpoints
│   ├── models.py     # SQLModel models
│   ├── database.py   # Database connection
│   └── auth.py       # JWT authentication
├── frontend/          # Next.js frontend
│   ├── app/          # App Router pages
│   ├── components/   # React components
│   └── lib/          # Utilities
├── docs/             # Documentation
├── specs/            # Spec-Kit specifications
└── CLAUDE.md         # Claude Code guidelines
```

## License

MIT License - Feel free to use and modify for your own projects.
