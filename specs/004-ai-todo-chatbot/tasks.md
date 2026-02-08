# Tasks: AI Todo Chatbot (Phase-III)

**Input**: Design documents from `/specs/004-ai-todo-chatbot/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend directory structure per implementation plan
- [X] T002 Create frontend directory structure per implementation plan
- [X] T003 [P] Initialize Python project with requirements.txt in backend/
- [X] T004 [P] Initialize TypeScript/React project with package.json in frontend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T005 Setup database schema and migrations framework in backend/
- [X] T006 [P] Implement Better Auth authentication framework with user scoping in backend/
- [X] T007 [P] Setup API routing and authentication middleware structure in backend/main.py
- [X] T008 Create base models/entities that all stories depend on (SQLModel + Neon DB) in backend/models.py
- [X] T009 Configure error handling and logging infrastructure for reliability in backend/
- [X] T010 Setup environment configuration management for stateless backend in backend/.env
- [X] T011 Implement user isolation middleware to enforce user_id scoping in backend/
- [X] T012 Create MCP server directory structure in backend/mcp/
- [X] T013 Setup MCP server with basic configuration in backend/mcp/mcp_server.py
- [X] T014 Create agent directory structure in backend/agent/
- [X] T015 Setup OpenAI agent framework in backend/agent/todo_agent.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Natural Language Task Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to manage their tasks using natural language conversations with an AI assistant, supporting add, list, complete, delete, and update operations.

**Independent Test**: Can be fully tested by having a user engage in a conversation with the AI to perform basic task operations and verify they are correctly processed and stored.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T016 [P] [US1] Contract test for POST /api/{user_id}/chat endpoint in backend/tests/contract/test_chat_api.py
- [X] T017 [P] [US1] Integration test for natural language task operations in backend/tests/integration/test_natural_language_tasks.py

### Implementation for User Story 1

- [X] T018 [P] [US1] Create Task model in backend/models.py
- [X] T019 [P] [US1] Create Conversation model in backend/models.py
- [X] T020 [P] [US1] Create Message model in backend/models.py
- [X] T021 [US1] Implement add_task MCP tool in backend/mcp/mcp_server.py
- [X] T022 [US1] Implement list_tasks MCP tool in backend/mcp/mcp_server.py
- [X] T023 [US1] Implement complete_task MCP tool in backend/mcp/mcp_server.py
- [X] T024 [US1] Implement delete_task MCP tool in backend/mcp/mcp_server.py
- [X] T025 [US1] Implement update_task MCP tool in backend/mcp/mcp_server.py
- [X] T026 [US1] Connect AI agent to MCP tools in backend/agent/todo_agent.py
- [X] T027 [US1] Implement chat endpoint POST /api/{user_id}/chat in backend/routes/chat.py
- [X] T028 [US1] Add validation and error handling to chat endpoint
- [X] T029 [US1] Add logging for task operations in backend/

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Persistent Conversations (Priority: P2)

**Goal**: Enable users to resume conversations with the AI assistant across multiple sessions, maintaining context and history of their interactions.

**Independent Test**: Can be tested by starting a conversation, ending it, and resuming with the AI remembering previous interactions.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US2] Contract test for conversation persistence in backend/tests/contract/test_conversation_persistence.py
- [ ] T031 [P] [US2] Integration test for conversation history retrieval in backend/tests/integration/test_conversation_history.py

### Implementation for User Story 2

- [ ] T032 [P] [US2] Enhance Conversation model with proper indexes in backend/models.py
- [ ] T033 [P] [US2] Enhance Message model with proper indexes in backend/models.py
- [ ] T034 [US2] Implement conversation history retrieval in backend/agent/todo_agent.py
- [ ] T035 [US2] Implement conversation history storage in backend/routes/chat.py
- [ ] T036 [US2] Add conversation_id validation to chat endpoint in backend/routes/chat.py
- [ ] T037 [US2] Integrate conversation history with AI agent in backend/agent/todo_agent.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - User Data Isolation (Priority: P3)

**Goal**: Ensure each user's tasks and conversations are securely isolated from other users, preventing unauthorized access to personal data.

**Independent Test**: Can be tested by verifying that users can only access their own tasks and conversations, not others'.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US3] Contract test for user data isolation in backend/tests/contract/test_user_isolation.py
- [ ] T039 [P] [US3] Integration test for cross-user access prevention in backend/tests/integration/test_cross_user_access.py

### Implementation for User Story 3

- [ ] T040 [P] [US3] Add user_id scoping to Task queries in backend/models.py
- [ ] T041 [P] [US3] Add user_id scoping to Conversation queries in backend/models.py
- [ ] T042 [P] [US3] Add user_id scoping to Message queries in backend/models.py
- [ ] T043 [US3] Enhance chat endpoint with user_id validation in backend/routes/chat.py
- [ ] T044 [US3] Add user_id validation to all MCP tools in backend/mcp/mcp_server.py
- [ ] T045 [US3] Implement user_id verification middleware in backend/

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 6: Frontend Implementation

**Goal**: Create the ChatKit-based UI that connects to the backend chat API

- [X] T046 [P] Setup ChatKit UI framework in frontend/App.tsx
- [X] T047 [P] Implement authentication flow with Better Auth in frontend/
- [X] T048 Connect frontend to backend chat API in frontend/
- [X] T049 Add error handling and user feedback mechanisms in frontend/
- [X] T050 Implement conversation history display in frontend/

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T051 [P] Documentation updates in docs/
- [ ] T052 Code cleanup and refactoring
- [ ] T053 Performance optimization across all stories
- [ ] T054 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [ ] T055 Security hardening
- [ ] T056 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Frontend Implementation (Phase 6)**: Depends on backend API completion
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/{user_id}/chat endpoint in backend/tests/contract/test_chat_api.py"
Task: "Integration test for natural language task operations in backend/tests/integration/test_natural_language_tasks.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in backend/models.py"
Task: "Create Conversation model in backend/models.py"
Task: "Create Message model in backend/models.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence