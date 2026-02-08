# Tasks: Chat API

**Input**: Design documents from `/specs/006-chat-api/`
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
- [X] T002 [P] Initialize Python project with requirements.txt in backend/
- [X] T003 [P] Install FastAPI and dependencies in backend/requirements.txt

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Setup database schema and migrations framework in backend/
- [X] T005 [P] Connect to Neon DB in backend/db.py
- [X] T006 Create base models/entities that all stories depend on (SQLModel + Neon DB) in backend/models.py
- [X] T007 Configure error handling and logging infrastructure for reliability in backend/
- [X] T008 Setup environment configuration management for stateless backend in backend/.env
- [X] T009 Implement user isolation middleware to enforce user_id scoping in backend/
- [X] T010 Implement Chat API as the stateless bridge between Frontend, AI Agent, MCP Tools, and Database
- [X] T011 Implement conversation history reloading from DB for every request
- [X] T012 Implement all task actions via MCP tools only
- [X] T013 Implement storage for every user message and assistant reply
- [X] T014 Implement clear error messages without crashes

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Chat Message Processing (Priority: P1) 🎯 MVP

**Goal**: Enable users to send messages to the AI assistant through the Chat API, which processes the message, interacts with MCP tools as needed, and returns a response. The system maintains conversation state in the database rather than in memory.

**Independent Test**: Can be fully tested by sending a message to the Chat API and verifying that it properly processes the message, calls the appropriate MCP tools, and returns a correct response.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T015 [P] [US1] Contract test for POST /api/{user_id}/chat endpoint in backend/tests/contract/test_chat_api.py
- [X] T016 [P] [US1] Integration test for chat message processing in backend/tests/integration/test_chat_message_processing.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create Conversation model in backend/models.py
- [X] T018 [P] [US1] Create Message model in backend/models.py
- [X] T019 [P] [US1] Create ToolCall model in backend/models.py
- [X] T020 [US1] Implement POST /api/{user_id}/chat endpoint in backend/routes/chat.py
- [X] T021 [US1] Add conversation history loading from DB in backend/routes/chat.py
- [X] T022 [US1] Add user message saving to DB in backend/routes/chat.py
- [X] T023 [US1] Connect AI agent to endpoint in backend/routes/chat.py
- [X] T024 [US1] Connect AI agent to MCP tools in backend/ai_agent.py
- [X] T025 [US1] Add assistant response saving to DB in backend/routes/chat.py
- [X] T026 [US1] Add response formatting to match API contract in backend/routes/chat.py
- [X] T027 [US1] Add validation and error handling to chat endpoint
- [X] T028 [US1] Add logging for chat operations in backend/

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Conversation Management (Priority: P2)

**Goal**: The Chat API manages conversation state by loading existing conversation history from the database and saving new messages to maintain context across requests. The system ensures conversation continuity without storing state in memory.

**Independent Test**: Can be tested by initiating a conversation, sending multiple messages, and verifying that the conversation history is properly maintained and used for context.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US2] Contract test for conversation management in backend/tests/contract/test_conversation_management.py
- [ ] T030 [P] [US2] Integration test for conversation continuity in backend/tests/integration/test_conversation_continuity.py

### Implementation for User Story 2

- [ ] T031 [P] [US2] Enhance Conversation model with proper indexes in backend/models.py
- [ ] T032 [P] [US2] Enhance Message model with proper indexes in backend/models.py
- [ ] T033 [US2] Implement conversation history retrieval in backend/ai_agent.py
- [ ] T034 [US2] Implement conversation history loading in backend/routes/chat.py
- [ ] T035 [US2] Add conversation_id validation to chat endpoint in backend/routes/chat.py
- [ ] T036 [US2] Integrate conversation history with AI agent in backend/ai_agent.py
- [ ] T037 [US2] Add conversation context validation in backend/

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - MCP Tool Integration (Priority: P3)

**Goal**: The Chat API integrates with MCP tools to perform task operations based on user requests. The system ensures all task-related actions go through the MCP tools rather than direct database access.

**Independent Test**: Can be tested by sending messages that trigger different MCP tools and verifying that the tools are called correctly and return appropriate results.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US3] Contract test for MCP tool integration in backend/tests/contract/test_mcp_integration.py
- [ ] T039 [P] [US3] Integration test for tool call execution in backend/tests/integration/test_tool_call_execution.py

### Implementation for User Story 3

- [ ] T040 [P] [US3] Add user_id scoping to Conversation queries in backend/models.py
- [ ] T041 [P] [US3] Add user_id scoping to Message queries in backend/models.py
- [ ] T042 [P] [US3] Add user_id scoping to ToolCall queries in backend/models.py
- [ ] T043 [US3] Enhance chat endpoint with user_id validation in backend/routes/chat.py
- [ ] T044 [US3] Add user_id validation to all MCP tools in backend/mcp_client.py
- [ ] T045 [US3] Implement user_id verification middleware in backend/
- [ ] T046 [US3] Implement MCP tool call tracking in backend/
- [ ] T047 [US3] Add tool call result processing in backend/ai_agent.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 6: Frontend Implementation

**Goal**: Create the ChatKit-based UI that connects to the backend chat API

- [ ] T048 [P] Setup ChatKit UI framework in frontend/App.tsx
- [ ] T049 [P] Implement authentication flow with Better Auth in frontend/
- [ ] T050 Connect frontend to backend chat API in frontend/
- [ ] T051 Add error handling and user feedback mechanisms in frontend/
- [ ] T052 Implement conversation history display in frontend/

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T053 [P] Documentation updates in docs/
- [ ] T054 Code cleanup and refactoring
- [ ] T055 Performance optimization across all stories
- [ ] T056 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [ ] T057 Security hardening
- [ ] T058 Run quickstart.md validation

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
Task: "Integration test for chat message processing in backend/tests/integration/test_chat_message_processing.py"

# Launch all models for User Story 1 together:
Task: "Create Conversation model in backend/models.py"
Task: "Create Message model in backend/models.py"
Task: "Create ToolCall model in backend/models.py"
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