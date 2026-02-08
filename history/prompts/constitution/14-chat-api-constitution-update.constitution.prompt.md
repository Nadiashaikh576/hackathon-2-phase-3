---
id: 14
title: Chat API Constitution Update
stage: constitution
date: 2026-02-07
surface: agent
model: Qwen
feature: ai-todo-chatbot
branch: main
user: Dell
command: /sp.constitution
labels: [constitution, ai, chatbot, api, backend]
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
SP.CONSTITUTION — SPEC-6 (FastAPI Chat API)
Mission

The Chat API is the stateless bridge between:

Frontend (ChatKit) ⇄ AI Agent ⇄ MCP Tools ⇄ Database
Core Rules

API must be stateless.

Every request must reload conversation history from DB.

All task actions must go via MCP tools only.

Every user message and assistant reply must be stored.

Errors must return clear messages (not crashes).
```

## Response snapshot

Updated the project constitution to emphasize Chat API principles as the stateless bridge between frontend, AI agent, MCP tools, and database. Updated dependent templates to reflect new Chat API-specific requirements.

## Outcome

- ✅ Impact: Updated constitution with stronger Chat API principles
- 🧪 Tests: No tests affected
- 📁 Files: Updated constitution.md and 3 template files
- 🔁 Next prompts: Ready for feature specification
- 🧠 Reflection: Successfully incorporated Chat API requirements into constitution

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin feature specification for Chat API