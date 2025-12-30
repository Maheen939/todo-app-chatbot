import re
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Request
from pydantic import BaseModel
from sqlmodel import select

from database import get_session
from models import Conversation, Message, Task
from auth import verify_token, TokenData


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    actions: Optional[list[dict]] = None


router = APIRouter(prefix="/api", tags=["chat"])


def get_or_create_conversation(conversation_id, user_id, session):
    if conversation_id:
        conv = session.get(Conversation, conversation_id)
        if conv and conv.user_id == user_id:
            return conv
    conv = Conversation(user_id=user_id)
    session.add(conv)
    session.commit()
    session.refresh(conv)
    return conv


def save_message(conversation_id, role, content, session):
    message = Message(conversation_id=conversation_id, role=role, content=content)
    session.add(message)
    conv = session.get(Conversation, conversation_id)
    if conv:
        conv.updated_at = datetime.utcnow()
    session.commit()
    return message


def get_user_from_request(request: Request) -> TokenData:
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return TokenData(sub="demo-user-1", email="demo@example.com")
    if auth_header.startswith("Bearer "):
        token = auth_header[7:]
    else:
        token = auth_header
    try:
        return verify_token(token)
    except Exception:
        return TokenData(sub="demo-user-1", email="demo@example.com")


def extract_task_id(message: str) -> Optional[int]:
    msg = message.lower()
    patterns = [r"task\s*#?(\d+)", r"#(\d+)", r"task\s+(\d+)"]
    for pattern in patterns:
        match = re.search(pattern, msg)
        if match:
            return int(match.group(1))
    return None


@router.post("/chat", response_model=ChatResponse)
async def chat(request: Request, chat_request: ChatRequest):
    user = get_user_from_request(request)
    user_id = user.sub

    session_gen = get_session()
    session = next(session_gen)

    try:
        conversation = get_or_create_conversation(chat_request.conversation_id, user_id, session)
        conversation_id = conversation.id

        save_message(conversation_id, "user", chat_request.message, session)

        response_text, actions = process_message(chat_request.message, user_id, session)

        save_message(conversation_id, "assistant", response_text, session)

        return ChatResponse(response=response_text, conversation_id=conversation_id, actions=actions)
    finally:
        session.close()


def process_message(message: str, user_id: str, session):
    msg = message.lower()
    actions = []

    # ADD TASK
    add_patterns = ["add", "create", "new task"]
    if any(p in msg for p in add_patterns):
        title = message
        for p in add_patterns:
            title = title.lower().replace(p, "").strip()
        title = title.strip('"').strip("'").strip()
        if not title:
            return "What would you like to name the task?", None

        task = Task(user_id=user_id, title=title, description="")
        session.add(task)
        session.commit()
        session.refresh(task)
        actions.append({"type": "create_task", "task_id": task.id, "title": title})
        return f"Added task #{task.id}: '{title}'", actions

    # LIST TASKS
    list_patterns = ["what do i need to do", "list tasks", "show tasks", "my tasks"]
    if any(p in msg for p in list_patterns):
        query = select(Task).where(Task.user_id == user_id)
        if "pending" in msg:
            query = query.where(Task.completed == False)
        elif "completed" in msg:
            query = query.where(Task.completed == True)

        query = query.order_by(Task.created_at.desc())
        tasks = session.exec(query).all()

        if not tasks:
            return "You have no tasks. Add one!", None

        actions.append({"type": "list_tasks", "count": len(tasks)})

        task_list = []
        for t in tasks:
            status = "[x]" if t.completed else "[ ]"
            task_list.append(f"{status} #{t.id}: {t.title}")

        response = "You have " + str(len(tasks)) + " task(s):\n\n" + "\n".join(task_list)
        return response, actions

    # MARK COMPLETE
    if "complete" in msg or "done" in msg:
        task_id = extract_task_id(message)
        if task_id:
            task = session.get(Task, task_id)
            if task and task.user_id == user_id:
                task.completed = True
                session.commit()
                actions.append({"type": "complete_task", "task_id": task_id})
                return f"Done! Marked #{task_id} as complete. [x]", actions
        return "Which task? Say: 'Complete task 1'", None

    # MARK INCOMPLETE
    if "incomplete" in msg or "undo" in msg:
        task_id = extract_task_id(message)
        if task_id:
            task = session.get(Task, task_id)
            if task and task.user_id == user_id:
                task.completed = False
                session.commit()
                actions.append({"type": "incomplete_task", "task_id": task_id})
                return f"Undone. Marked #{task_id} as pending. [ ]", actions
        return "Which task? Say: 'Undo task 1'", None

    # DELETE TASK
    if "delete" in msg or "remove" in msg:
        task_id = extract_task_id(message)
        if task_id:
            task = session.get(Task, task_id)
            if task and task.user_id == user_id:
                task_title = task.title
                session.delete(task)
                session.commit()
                actions.append({"type": "delete_task", "task_id": task_id})
                return f"Deleted #{task_id} '{task_title}'.", actions
        return "Which task? Say: 'Delete task 1'", None

    # GREETING
    if "hello" in msg or "hi" in msg:
        return (
            "Hi! Your Todo Assistant is ready!\n\nTry:\n"
            "- 'What do I need to do?' - List tasks\n"
            "- 'Add buy groceries' - Create task\n"
            "- 'Complete task 1' - Mark done\n"
            "- 'Delete task 2' - Remove task\n"
            "- 'Help' - See all commands"
        ), None

    # HELP
    if "help" in msg:
        return (
            "Commands:\n"
            "- 'What do I need to do?' - List all\n"
            "- 'Add [name]' - Create task\n"
            "- 'Complete task [id]' - Mark done\n"
            "- 'Undo task [id]' - Mark pending\n"
            "- 'Delete task [id]' - Remove task"
        ), None

    return f"I got: '{message}'. Try 'Help' for commands.", None


@router.get("/tasks")
async def list_tasks(status: str = "all"):
    user_id = "demo-user-1"
    session_gen = get_session()
    session = next(session_gen)

    try:
        query = select(Task).where(Task.user_id == user_id)
        if status == "pending":
            query = query.where(Task.completed == False)
        elif status == "completed":
            query = query.where(Task.completed == True)

        query = query.order_by(Task.created_at.desc())
        tasks = session.exec(query).all()

        return {
            "tasks": [{"id": t.id, "title": t.title, "completed": t.completed} for t in tasks],
            "total": len(tasks)
        }
    finally:
        session.close()
