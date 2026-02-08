---
id: 19
title: Database Constitution Update
stage: constitution
date: 2026-02-07
surface: agent
model: Qwen
feature: ai-todo-chatbot
branch: main
user: Dell
command: /sp.constitution
labels: [constitution, database, neon, sqlmodel, backend]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - null
---

## Prompt

```
SP.CONSTITUTION — SPEC-7 (Database)
Mission

The database is the single source of truth for:

Tasks

Conversations

Messages

Core Rules

All persistent data lives in Neon PostgreSQL.

Use SQLModel ORM.

Every record must have timestamps.

Data must be linked via foreign keys.

Each user can only access their own data.
```

## Response snapshot

Updated the project constitution to emphasize database principles as the single source of truth for Tasks, Conversations, and Messages. Added specific requirements for Neon PostgreSQL, SQLModel ORM, timestamps, foreign keys, and user data isolation. Updated dependent templates to reflect new Database Source of Truth Control principle.

## Outcome

- ✅ Impact: Updated constitution with stronger database principles
- 🧪 Tests: No tests affected
- 📁 Files: Updated constitution.md and 3 template files
- 🔁 Next prompts: Ready for feature specification
- 🧠 Reflection: Successfully incorporated database requirements into constitution

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin feature specification with new database principles