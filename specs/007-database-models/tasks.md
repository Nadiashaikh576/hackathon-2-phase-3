# Tasks: Database Models

**Input**: Design documents from `/specs/007-database-models/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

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
- [X] T003 [P] Install SQLModel and dependencies in backend/requirements.txt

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
- [X] T010 Implement database as the single source of truth for Tasks, Conversations, Messages
- [X] T011 Store all persistent data in Neon PostgreSQL
- [X] T012 Use SQLModel ORM for all database interactions
- [X] T013 Ensure every record has timestamps (created_at, updated_at)
- [X] T014 Link data via foreign keys to maintain referential integrity
- [X] T015 Ensure each user can only access their own data

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Task Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to create, update, complete, and delete tasks in the system. The system stores all task information in the database with proper indexing for efficient retrieval.

**Independent Test**: Can be fully tested by creating tasks, updating their status, and verifying they are properly stored and retrieved from the database.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US1] Contract test for Task CRUD operations in backend/tests/contract/test_task_crud.py
- [ ] T017 [P] [US1] Integration test for task management in backend/tests/integration/test_task_management.py

### Implementation for User Story 1

- [X] T018 [P] [US1] Create Task model in backend/models.py
- [X] T019 [US1] Implement Task model fields (id, user_id, title, description, completed, created_at, updated_at) in backend/models.py
- [X] T020 [US1] Add Task model validation rules in backend/models.py
- [X] T021 [US1] Add user_id indexing to Task model in backend/models.py
- [X] T022 [US1] Add completed field with default false to Task model in backend/models.py
- [X] T023 [US1] Create Task CRUD operations in backend/services/task_service.py
- [X] T024 [US1] Implement create_task function in backend/services/task_service.py
- [X] T025 [US1] Implement get_tasks function in backend/services/task_service.py
- [X] T026 [US1] Implement update_task function in backend/services/task_service.py
- [X] T027 [US1] Implement delete_task function in backend/services/task_service.py
- [X] T028 [US1] Add user_id scoping to Task operations in backend/services/task_service.py
- [X] T029 [US1] Add validation for required fields in backend/services/task_service.py
- [X] T030 [US1] Add logging for Task operations in backend/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Conversation Management (Priority: P2)

**Goal**: Enable users to participate in conversations with the AI assistant. The system maintains conversation history with all associated messages in the database.

**Independent Test**: Can be tested by creating conversations, adding messages, and verifying the conversation history is properly maintained.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US2] Contract test for Conversation CRUD operations in backend/tests/contract/test_conversation_crud.py
- [ ] T032 [P] [US2] Integration test for conversation management in backend/tests/integration/test_conversation_management.py

### Implementation for User Story 2

- [X] T033 [P] [US2] Create Conversation model in backend/models.py
- [X] T034 [US2] Implement Conversation model fields (id, user_id, created_at, updated_at) in backend/models.py
- [X] T035 [US2] Add Conversation model validation rules in backend/models.py
- [X] T036 [US2] Add user_id indexing to Conversation model in backend/models.py
- [X] T037 [US2] Create Conversation CRUD operations in backend/services/conversation_service.py
- [X] T038 [US2] Implement create_conversation function in backend/services/conversation_service.py
- [X] T039 [US2] Implement get_conversations function in backend/services/conversation_service.py
- [X] T040 [US2] Implement get_conversation_by_id function in backend/services/conversation_service.py
- [X] T041 [US2] Add user_id scoping to Conversation operations in backend/services/conversation_service.py
- [X] T042 [US2] Add validation for required fields in backend/services/conversation_service.py
- [X] T043 [US2] Add logging for Conversation operations in backend/services/conversation_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Message Storage & Retrieval (Priority: P3)

**Goal**: Implement storage of all messages exchanged between users and the AI assistant, maintaining the conversation flow and context.

**Independent Test**: Can be tested by sending various messages and verifying they are correctly stored and retrieved with proper metadata.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T044 [P] [US3] Contract test for Message CRUD operations in backend/tests/contract/test_message_crud.py
- [ ] T045 [P] [US3] Integration test for message storage and retrieval in backend/tests/integration/test_message_storage_retrieval.py

### Implementation for User Story 3

- [X] T046 [P] [US3] Create Message model in backend/models.py
- [X] T047 [US3] Implement Message model fields (id, user_id, conversation_id, role, content, created_at) in backend/models.py
- [X] T048 [US3] Add Message model validation rules in backend/models.py
- [X] T049 [US3] Add user_id and conversation_id indexing to Message model in backend/models.py
- [X] T050 [US3] Add foreign key relationship between Message and Conversation in backend/models.py
- [X] T051 [US3] Restrict role field to 'user' or 'assistant' values in backend/models.py
- [X] T052 [US3] Create Message CRUD operations in backend/services/message_service.py
- [X] T053 [US3] Implement create_message function in backend/services/message_service.py
- [X] T054 [US3] Implement get_messages_by_conversation function in backend/services/message_service.py
- [X] T055 [US3] Implement get_messages_by_user function in backend/services/message_service.py
- [X] T056 [US3] Add user_id and conversation_id scoping to Message operations in backend/services/message_service.py
- [X] T057 [US3] Add validation for required fields in backend/services/message_service.py
- [X] T058 [US3] Add logging for Message operations in backend/services/message_service.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 6: Testing & Validation

**Goal**: Validate all database models and ensure they work as expected

- [X] T059 [P] Manual test: Create sample Task records in backend/tests/manual/test_sample_tasks.py
- [X] T060 [P] Manual test: Create sample Conversation records in backend/tests/manual/test_sample_conversations.py
- [X] T061 [P] Manual test: Create sample Message records in backend/tests/manual/test_sample_messages.py
- [X] T062 [P] Manual test: Query relationships between entities in backend/tests/manual/test_relationship_queries.py

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T063 [P] Documentation updates in docs/
- [X] T064 Code cleanup and refactoring
- [X] T065 Performance optimization across all stories
- [X] T066 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T067 Security hardening
- [X] T068 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US2 for Conversation model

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
Task: "Contract test for Task CRUD operations in backend/tests/contract/test_task_crud.py"
Task: "Integration test for task management in backend/tests/integration/test_task_management.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in backend/models.py"
Task: "Implement Task model fields in backend/models.py"
Task: "Add Task model validation rules in backend/models.py"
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