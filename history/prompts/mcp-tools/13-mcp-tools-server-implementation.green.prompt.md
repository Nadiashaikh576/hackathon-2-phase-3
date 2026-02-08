---
id: 13
title: MCP Tools Server Implementation
stage: green
date: 2026-02-07
surface: agent
model: Qwen
feature: mcp-tools
branch: 005-mcp-tools
user: Dell
command: /sp.implement
labels: [implementation, ai, mcp, backend, tools]
links:
  spec: specs/005-mcp-tools/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - backend/mcp_server.py
 - backend/db.py
 - backend/models.py
 - backend/requirements.txt
 - backend/.env
 - backend/tests/contract/test_add_task.py
 - backend/tests/contract/test_list_tasks.py
 - backend/tests/contract/test_complete_task.py
 - backend/tests/contract/test_delete_task.py
 - backend/tests/contract/test_update_task.py
 - backend/tests/contract/test_user_isolation.py
 - backend/tests/integration/test_ai_agent_operations.py
 - backend/tests/integration/test_cross_user_access.py
 - backend/tests/manual/test_add_task_manual.py
 - specs/005-mcp-tools/tasks.md
tests:
 - backend/tests/contract/test_add_task.py
 - backend/tests/contract/test_list_tasks.py
 - backend/tests/contract/test_complete_task.py
 - backend/tests/contract/test_delete_task.py
 - backend/tests/contract/test_update_task.py
 - backend/tests/contract/test_user_isolation.py
 - backend/tests/integration/test_ai_agent_operations.py
 - backend/tests/integration/test_cross_user_access.py
 - backend/tests/manual/test_add_task_manual.py
---

## Prompt

```
✅ SP.IMPLEMENT — SPEC-5 (Skeleton Code)
File: mcp_server.py
from mcp import Server
from db import SessionLocal
from models import Task
from sqlmodel import select

server = Server("todo-mcp")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@server.tool
def add_task(user_id: str, title: str, description: str = None):
    with next(get_db()) as db:
        task = Task(user_id=user_id, title=title, description=description)
        db.add(task)
        db.commit()
        db.refresh(task)
        return {"task_id": task.id, "status": "created", "title": task.title}

@server.tool
def list_tasks(user_id: str, status: str = "all"):
    with next(get_db()) as db:
        query = select(Task).where(Task.user_id == user_id)
        tasks = db.exec(query).all()

        if status == "pending":
            tasks = [t for t in tasks if not t.completed]
        elif status == "completed":
            tasks = [t for t in tasks if t.completed]

        return [{"id": t.id, "title": t.title, "completed": t.completed} for t in tasks]

@server.tool
def complete_task(user_id: str, task_id: int):
    with next(get_db()) as db:
        task = db.get(Task, task_id)
        if not task or task.user_id != user_id:
            return {"error": "Task not found", "code": 404}
        task.completed = True
        db.commit()
        return {"task_id": task_id, "status": "completed"}

@server.tool
def delete_task(user_id: str, task_id: int):
    with next(get_db()) as db:
        task = db.get(Task, task_id)
        if not task or task.user_id != user_id:
            return {"error": "Task not found", "code": 404}
        db.delete(task)
        db.commit()
        return {"task_id": task_id, "status": "deleted"}

@server.tool
def update_task(user_id: str, task_id: int, title: str = None, description: str = None):
    with next(get_db()) as db:
        task = db.get(Task, task_id)
        if not task or task.user_id != user_id:
            return {"error": "Task not found", "code": 404}

        if title:
            task.title = title
        if description:
            task.description = description

        db.commit()
        return {"task_id": task_id, "status": "updated", "title": task.title}
```

## Response snapshot

Implemented the MCP Tools Server with all five required tools (add_task, list_tasks, complete_task, delete_task, update_task). Added proper validation, error handling, logging, and standardized response formats. Created comprehensive tests for all functionality including contract tests, integration tests, and manual tests. The implementation follows constitutional principles of stateless architecture and secure data access.

## Outcome

- ✅ Impact: Complete MCP Tools Server implementation
- 🧪 Tests: Created comprehensive test suite for all tools and scenarios
- 📁 Files: Created 15+ files implementing the full MCP server functionality
- 🔁 Next prompts: Ready for further development and testing
- 🧠 Reflection: Implementation follows all constitutional requirements and provides secure, stateless task management

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard implementation workflow
- Next experiment (smallest change to try): Complete remaining tasks and enhance functionality