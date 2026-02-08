# Implementation Plan: AI Todo Chatbot (Phase-III)

**Branch**: `004-ai-todo-chatbot` | **Date**: 2026-02-07 | **Spec**: [link to spec](../specs/004-ai-todo-chatbot/spec.md)
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a stateless AI Todo Chatbot using FastAPI + OpenAI Agents SDK + Official MCP SDK, with persistence in Neon PostgreSQL and UI via OpenAI ChatKit. The system follows a stateless architecture where the FastAPI server does not retain session state in memory, and the AI agent exclusively uses MCP tools for all task operations.

## Technical Context

**Language/Version**: Python 3.11, TypeScript 5.x
**Primary Dependencies**: FastAPI, OpenAI Agents SDK, Official MCP SDK, SQLModel, Neon PostgreSQL, Better Auth, ChatKit
**Storage**: Neon PostgreSQL with SQLModel ORM
**Testing**: pytest for backend, Jest for frontend
**Target Platform**: Web application (server-side API + browser-based UI)
**Project Type**: Web application (separate frontend and backend)
**Performance Goals**: <3 second response time for chat interactions, 95% accuracy in tool selection
**Constraints**: Stateless architecture (no session data in memory), user data isolation by user_id
**Scale/Scope**: Support multiple concurrent users with proper data isolation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Gates determined based on constitution file:
- Stateless Backend Architecture: Verify FastAPI server does not retain session state in memory
- Tool-Based AI Control: Confirm AI agent exclusively uses MCP tools for all task operations
- Reliability & Error Handling: Ensure system gracefully handles missing tasks, invalid inputs, and database failures
- Modularity & Separation of Concerns: Validate clear separation between frontend, API, AI, MCP, and data layers
- Security & Authentication: Verify every request is associated with authenticated user and data is scoped to user_id

## Project Structure

### Documentation (this feature)

```text
specs/004-ai-todo-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
/backend
├── main.py              # FastAPI application entry point
├── database.py          # Database connection and session management
├── models.py            # SQLModel database models (Task, Conversation, Message)
├── routes/
│   └── chat.py          # Chat endpoint implementation
├── agent/
│   └── todo_agent.py    # AI agent implementation
├── mcp/
│   └── mcp_server.py    # MCP server with task tools
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

/frontend
├── package.json
├── App.tsx              # Main ChatKit UI component
└── public/

tests/
├── contract/
├── integration/
└── unit/
```

**Structure Decision**: Web application structure with separate backend and frontend directories to maintain clear separation between API, AI, MCP, and UI layers as required by the constitution.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|