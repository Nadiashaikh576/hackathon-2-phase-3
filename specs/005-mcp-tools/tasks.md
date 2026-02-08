# Tasks: MCP Tools Server

**Input**: Design documents from `/specs/005-mcp-tools/`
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
- [X] T003 [P] Install MCP SDK and dependencies in backend/requirements.txt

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

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - AI Agent Task Operations (Priority: P1) 🎯 MVP

**Goal**: Enable AI agents to perform task operations (add, list, complete, delete, update) through standardized MCP tools that interface with the database.

**Independent Test**: Can be fully tested by simulating AI agent requests to each MCP tool and verifying that operations are performed correctly in the database with proper user isolation.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Contract test for add_task MCP tool in backend/tests/contract/test_add_task.py
- [X] T011 [P] [US1] Contract test for list_tasks MCP tool in backend/tests/contract/test_list_tasks.py
- [X] T012 [P] [US1] Contract test for complete_task MCP tool in backend/tests/contract/test_complete_task.py
- [X] T013 [P] [US1] Contract test for delete_task MCP tool in backend/tests/contract/test_delete_task.py
- [X] T014 [P] [US1] Contract test for update_task MCP tool in backend/tests/contract/test_update_task.py
- [X] T015 [P] [US1] Integration test for AI agent task operations in backend/tests/integration/test_ai_agent_operations.py

### Implementation for User Story 1

- [X] T016 [US1] Implement add_task tool in backend/mcp_server.py
- [X] T017 [US1] Implement list_tasks tool in backend/mcp_server.py
- [X] T018 [US1] Implement complete_task tool in backend/mcp_server.py
- [X] T019 [US1] Implement delete_task tool in backend/mcp_server.py
- [X] T020 [US1] Implement update_task tool in backend/mcp_server.py
- [X] T021 [US1] Add validation and error handling to all tools in backend/mcp_server.py
- [X] T022 [US1] Add standardized response formatting to all tools in backend/mcp_server.py
- [X] T023 [US1] Add logging for tool operations in backend/mcp_server.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Secure Data Access (Priority: P2)

**Goal**: Ensure that all data operations are properly authenticated and that users can only access their own data. The system prevents unauthorized access and enforces proper user isolation.

**Independent Test**: Can be tested by attempting cross-user access attempts and verifying that the system properly restricts access to only the authenticated user's data.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US2] Contract test for user isolation in backend/tests/contract/test_user_isolation.py
- [X] T025 [P] [US2] Integration test for cross-user access prevention in backend/tests/integration/test_cross_user_access.py

### Implementation for User Story 2

- [X] T026 [P] [US2] Add user_id validation to add_task tool in backend/mcp_server.py
- [X] T027 [P] [US2] Add user_id validation to list_tasks tool in backend/mcp_server.py
- [X] T028 [P] [US2] Add user_id validation to complete_task tool in backend/mcp_server.py
- [X] T029 [P] [US2] Add user_id validation to delete_task tool in backend/mcp_server.py
- [X] T030 [P] [US2] Add user_id validation to update_task tool in backend/mcp_server.py
- [X] T031 [US2] Implement user data isolation checks in backend/mcp_server.py
- [X] T032 [US2] Add proper error responses for unauthorized access attempts in backend/mcp_server.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Reliable Error Handling (Priority: P3)

**Goal**: Handle errors gracefully and provide meaningful error responses to AI agents. Maintain system stability even when encountering invalid inputs or database issues.

**Independent Test**: Can be tested by providing invalid inputs to MCP tools and verifying that appropriate error responses are returned without system crashes.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T033 [P] [US3] Contract test for error handling in backend/tests/contract/test_error_handling.py
- [X] T034 [P] [US3] Integration test for database failure handling in backend/tests/integration/test_db_failure_handling.py

### Implementation for User Story 3

- [X] T035 [P] [US3] Add input validation for task_id in backend/mcp_server.py
- [X] T036 [P] [US3] Add input validation for user_id in backend/mcp_server.py
- [X] T037 [US3] Implement database failure handling in backend/mcp_server.py
- [X] T038 [US3] Add proper error responses for invalid inputs in backend/mcp_server.py
- [X] T039 [US3] Add proper error responses for database failures in backend/mcp_server.py
- [X] T040 [US3] Add error logging in backend/mcp_server.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 6: Testing & Validation

**Goal**: Validate all MCP tools manually and ensure they work as expected

- [X] T041 [P] Manual test: Add task via MCP tool in backend/tests/manual/test_add_task_manual.py
- [X] T042 [P] Manual test: List tasks via MCP tool in backend/tests/manual/test_list_tasks_manual.py
- [X] T043 [P] Manual test: Complete task via MCP tool in backend/tests/manual/test_complete_task_manual.py
- [X] T044 [P] Manual test: Update task via MCP tool in backend/tests/manual/test_update_task_manual.py
- [X] T045 [P] Manual test: Delete task via MCP tool in backend/tests/manual/test_delete_task_manual.py

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T046 [P] Documentation updates in docs/
- [X] T047 Code cleanup and refactoring
- [X] T048 Performance optimization across all stories
- [X] T049 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T050 Security hardening
- [X] T051 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Testing (Phase 6)**: Depends on all user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1 functionality
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds on US1/US2 functionality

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
Task: "Contract test for add_task MCP tool in backend/tests/contract/test_add_task.py"
Task: "Contract test for list_tasks MCP tool in backend/tests/contract/test_list_tasks.py"
Task: "Contract test for complete_task MCP tool in backend/tests/contract/test_complete_task.py"
Task: "Contract test for delete_task MCP tool in backend/tests/contract/test_delete_task.py"
Task: "Contract test for update_task MCP tool in backend/tests/contract/test_update_task.py"

# Launch all tools for User Story 1 together:
Task: "Implement add_task tool in backend/mcp_server.py"
Task: "Implement list_tasks tool in backend/mcp_server.py"
Task: "Implement complete_task tool in backend/mcp_server.py"
Task: "Implement delete_task tool in backend/mcp_server.py"
Task: "Implement update_task tool in backend/mcp_server.py"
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