---
id: 1
title: Update AI Chatbot Constitution
stage: constitution
date: 2026-02-07
surface: agent
model: Qwen
feature: ai-chatbot
branch: main
user: Dell
command: /sp.constitution
labels: [constitution, ai, chatbot, mcp, backend]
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
/sp.constitution Project Title: Todo AI Chatbot (Phase-III)
Purpose

Phase-III extends the in-memory and database-based Todo application into an AI-powered conversational system that enables users to manage tasks using natural language. The system will follow a stateless architecture, using an MCP (Model Context Protocol) server and AI agents to handle task operations reliably through a structured backend.

Scope

This phase introduces:

A conversational AI interface for task management

Tool-based AI decision-making using OpenAI Agents SDK

An MCP server exposing task operations as callable tools

A FastAPI-based stateless chat endpoint

Persistent storage of conversations and tasks in Neon PostgreSQL

Secure user authentication via Better Auth

A ChatKit-based frontend UI

Core Principles

The system must adhere to the following principles:

Stateless Backend:

The FastAPI server will not retain session state in memory

Conversation history will be stored and retrieved from the database per request

Tool-Based AI Control:

The AI agent must use MCP tools for all task operations

Direct database access by the AI is not allowed

Reliability & Error Handling:

The system must gracefully handle missing tasks, invalid inputs, and database failures

Clear, friendly confirmations must be returned after every action

Modularity:

Separation of concerns between:

Frontend (ChatKit UI)

API Layer (FastAPI)

AI Layer (OpenAI Agents SDK)

MCP Layer (Task tools)

Data Layer (SQLModel + Neon DB)

Security & Authentication:

Every request must be associated with an authenticated user

All task and conversation data must be scoped to user_id

Key Capabilities

The system must support, via natural language:

Adding tasks

Listing tasks (all, pending, completed)

Completing tasks

Deleting tasks

Updating task title/description

Deliverables (Phase-III)

The repository must include:

/frontend → ChatKit-based UI

/backend → FastAPI + OpenAI Agents SDK + MCP Server

/specs → Updated specifications for:

Agent behavior

MCP tools

API endpoints

Database models

Database migration scripts

README with setup and run instructions

Success Criteria

Phase-III is considered successful when:

Users can manage todos via chat in plain English

AI consistently calls correct MCP tools

Conversations persist across server restarts

System remains stateless at runtime

All operations are stored correctly in Neon PostgreSQL
```

## Response snapshot

Updated the project constitution to reflect the Todo AI Chatbot (Phase-III) project with new principles around stateless architecture, tool-based AI control, reliability, modularity, and security. Updated dependent templates to align with the new constitution.

## Outcome

- ✅ Impact: Updated constitution and dependent templates to reflect AI chatbot project
- 🧪 Tests: No tests affected
- 📁 Files: Updated constitution.md and 3 template files
- 🔁 Next prompts: Ready for feature specification
- 🧠 Reflection: Successfully transitioned from security-focused auth to AI chatbot principles

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): Standard constitution update
- Next experiment (smallest change to try): Begin feature specification for AI chatbot