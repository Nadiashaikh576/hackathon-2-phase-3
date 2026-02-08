<!--
Sync Impact Report:
Version change: 1.4.0 → 1.5.0
Modified principles: Enhanced Data Layer principles with more specific database requirements
Added sections: Database-specific principles and requirements
Removed sections: None
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Todo AI Chatbot (Phase-III) Constitution

## Core Principles

### Stateless Backend Architecture
The FastAPI server must not retain session state in memory. Conversation history must be stored and retrieved from the database per request. This enables horizontal scaling and prevents data loss during server restarts. All stateful information must be persisted in Neon PostgreSQL.

### Chat API Bridge Control
The Chat API is the stateless bridge between: Frontend (ChatKit) ⇄ AI Agent ⇄ MCP Tools ⇄ Database. Every request must reload conversation history from DB. All task actions must go via MCP tools only. Every user message and assistant reply must be stored. Errors must return clear messages (not crashes). This ensures proper separation of concerns and reliable message flow.

### Tool-Based AI Control
The AI agent must exclusively use MCP tools for all task operations. Direct database access by the AI is prohibited. This ensures that all operations go through proper API layers and maintain security boundaries. The AI must rely on structured tools rather than attempting direct data manipulation.

### MCP Server Gateway Control
The MCP Server is the only gateway between the AI Agent and the database. It must be stateless, secure, with tool-only access (no direct DB access by AI), and deterministic and reliable. The AI Agent never touches the database directly. All data operations must go through MCP tools. Each tool must validate inputs before executing. Every action must be logged. Tools must only operate on the requesting user's data.

### Database Source of Truth Control
The database is the single source of truth for: Tasks, Conversations, Messages. All persistent data lives in Neon PostgreSQL. Use SQLModel ORM. Every record must have timestamps. Data must be linked via foreign keys. Each user can only access their own data. This ensures data consistency, integrity, and proper user isolation.

### Reliability & Error Handling
The system must gracefully handle missing tasks, invalid inputs, and database failures. Clear, friendly confirmations must be returned after every action. Error conditions must be anticipated and handled appropriately without crashing the system. User-friendly error messages must be provided for all failure scenarios.

### Modularity & Separation of Concerns
Clear separation must be maintained between:
- Frontend (ChatKit UI)
- API Layer (FastAPI)
- AI Layer (OpenAI Agents SDK)
- MCP Layer (Task tools)
- Data Layer (SQLModel + Neon DB)
This ensures maintainability, testability, and scalability of individual components.

### Security & Authentication
Every request must be associated with an authenticated user. All task and conversation data must be scoped to user_id. Authentication must be handled via Better Auth. User isolation must be enforced at the database level to prevent unauthorized access to other users' data.

## Additional Constraints

### Architecture Standards
Backend: FastAPI with OpenAI Agents SDK and MCP Server. Frontend: ChatKit-based UI. Database: Neon PostgreSQL with SQLModel ORM. Authentication: Better Auth. AI Processing: OpenAI Agents SDK with MCP tools. These technologies provide the foundation for implementing the stateless AI chatbot system.

### Data Management Requirements
Conversation history must be persisted in the database. Task operations must be logged for audit purposes. User data must be isolated by user_id in all queries. Database migrations must be version-controlled. All data access must go through proper API endpoints rather than direct database queries. Every record must have timestamps (created_at, updated_at). Data must be linked via foreign keys to maintain referential integrity.

### AI Interaction Protocols
Natural language processing must translate to structured tool calls. The AI must confirm critical operations before executing them. Tool responses must be translated into natural language for the user. The system must handle ambiguous user requests gracefully. Conversations must maintain context across multiple exchanges.

## Success Criteria

### Functional Requirements
Users can manage todos via chat in plain English. AI consistently calls correct MCP tools. Conversations persist across server restarts. System remains stateless at runtime. All operations are stored correctly in Neon PostgreSQL. These criteria ensure the AI chatbot functions as intended.

### Performance Requirements
Response times must be acceptable for real-time conversation. The system must handle concurrent users without degradation. Database queries must be optimized to prevent bottlenecks. MCP server must respond to tool calls efficiently. Error recovery must be quick and transparent to users.

### Security Requirements
Authentication must be verified for every request. User data must be properly isolated. AI tools must operate within defined permissions. No direct database access from AI agents. Secure handling of API keys and credentials. These requirements ensure the security model is properly implemented.

## Governance

All code changes must comply with these constitutional principles. Any deviation from these principles must be documented with clear justification. Amendments to this constitution require explicit approval and must follow the established versioning policy. This ensures the stateless AI chatbot approach remains central to all development decisions.

**Version**: 1.5.0 | **Ratified**: 2026-01-15 | **Last Amended**: 2026-02-07