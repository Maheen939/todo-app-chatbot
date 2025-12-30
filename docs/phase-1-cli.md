---
sidebar_position: 2
title: Phase 1: CLI Application
---

# Phase 1: CLI Todo Application

The foundation of our project - a simple in-memory Python CLI todo application.

## Features

- **Add tasks** - Create new todo items
- **List tasks** - View all tasks with status
- **Complete tasks** - Mark tasks as done
- **Delete tasks** - Remove tasks
- **In-memory storage** - Data persists while running

## Code Overview

### Main Application (`todo.py`)

```python
class TodoList:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add(self, title):
        task = {"id": self.next_id, "title": title, "completed": False}
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self):
        return self.tasks

    def complete(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return task
        return None

    def delete(self, task_id):
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
```

### Interactive CLI

```python
def main():
    todo = TodoList()

    while True:
        cmd = input("todo> ").strip()

        if cmd.startswith("add "):
            title = cmd[4:]
            task = todo.add(title)
            print(f"Added: {title}")

        elif cmd == "list":
            for t in todo.list_tasks():
                status = "[x]" if t["completed"] else "[ ]"
                print(f"{status} #{t['id']}: {t['title']}")

        elif cmd.startswith("complete "):
            task_id = int(cmd[9:])
            todo.complete(task_id)
            print(f"Completed task #{task_id}")

        elif cmd.startswith("delete "):
            task_id = int(cmd[7:])
            todo.delete(task_id)
            print(f"Deleted task #{task_id}")

        elif cmd in ["exit", "quit"]:
            break
```

## Running Phase 1

```bash
cd phase1-cli
python todo.py
```

## Commands

| Command | Description |
|---------|-------------|
| `add <title>` | Add a new task |
| `list` | List all tasks |
| `complete <id>` | Mark task as complete |
| `delete <id>` | Delete a task |
| `exit` | Exit the application |

## Example Session

```
todo> add Buy groceries
Added: Buy groceries
todo> add Finish homework
Added: Finish homework
todo> list
[ ] #1: Buy groceries
[ ] #2: Finish homework
todo> complete 1
Completed task #1
todo> list
[x] #1: Buy groceries
[ ] #2: Finish homework
todo> delete 2
Deleted task #2
todo> exit
```

## Key Takeaways

This phase establishes the core todo functionality that will be extended in subsequent phases. The simple in-memory design allows us to focus on the fundamental operations before adding persistence and web interfaces.
