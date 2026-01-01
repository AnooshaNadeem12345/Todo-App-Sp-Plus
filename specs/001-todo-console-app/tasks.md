# Tasks: Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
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

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Initialize Python 3.13 project with pyproject.toml
- [X] T003 [P] Create empty source files: src/__init__.py, src/main.py, src/models.py, src/repository.py, src/cli.py
- [X] T004 Create README.md with setup and demo instructions
- [X] T005 Create pyproject.toml with basic project metadata

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 [P] Create Task dataclass in src/models.py with id, title, description, completed attributes
- [X] T007 Create in-memory repository in src/repository.py with dictionary storage and auto-ID generation
- [X] T008 Implement basic CLI menu structure in src/cli.py with placeholder functions
- [X] T009 Create main application entry point in src/main.py that initializes repository and runs CLI loop
- [X] T010 Implement error handling and validation utilities

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description to the todo list

**Independent Test**: Can successfully add a new task with a title and optional description via the console interface and verify it appears in the task list.

### Implementation for User Story 1

- [X] T011 [US1] Implement create_task function in src/repository.py with auto-ID assignment
- [X] T012 [US1] Implement add_task CLI function in src/cli.py to handle user input and call repository
- [X] T013 [US1] Add "Add Task" option to main menu in src/cli.py
- [X] T014 [US1] Add input validation for task title in src/cli.py (non-empty check)
- [X] T015 [US1] Implement error handling for invalid inputs in src/cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks with their status (complete/incomplete), ID, title, and description

**Independent Test**: Can successfully list all tasks with their ID, title, status (complete/incomplete), and description in a readable format.

### Implementation for User Story 2

- [X] T016 [US2] Implement list_tasks function in src/repository.py to return all tasks
- [X] T017 [US2] Implement view_tasks CLI function in src/cli.py to display tasks with status indicators (●/○)
- [X] T018 [US2] Add "List Tasks" option to main menu in src/cli.py
- [X] T019 [US2] Format task display with ID, title, status indicator, and description in src/cli.py
- [X] T020 [US2] Handle case where no tasks exist with appropriate message in src/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Enable users to update the title or description of existing tasks by specifying the task ID

**Independent Test**: Can successfully update the title or description of an existing task by specifying its ID.

### Implementation for User Story 3

- [X] T021 [US3] Implement update_task function in src/repository.py to modify task details
- [X] T022 [US3] Implement update_task CLI function in src/cli.py to handle user input and call repository
- [X] T023 [US3] Add "Update Task" option to main menu in src/cli.py
- [X] T024 [US3] Add input validation for task ID and new details in src/cli.py
- [X] T025 [US3] Implement error handling for non-existent task IDs in src/cli.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Enable users to delete tasks by specifying their ID

**Independent Test**: Can successfully delete a task by specifying its ID.

### Implementation for User Story 4

- [X] T026 [US4] Implement delete_task function in src/repository.py to remove tasks
- [X] T027 [US4] Implement delete_task CLI function in src/cli.py to handle user input and call repository
- [X] T028 [US4] Add "Delete Task" option to main menu in src/cli.py
- [X] T029 [US4] Add input validation for task ID in src/cli.py
- [X] T030 [US4] Implement error handling for non-existent task IDs in src/cli.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to toggle the completion status of tasks by specifying their ID

**Independent Test**: Can successfully toggle the completion status of a task by specifying its ID.

### Implementation for User Story 5

- [X] T031 [US5] Implement toggle_task_status function in src/repository.py to flip completion status
- [X] T032 [US5] Implement toggle_task_status CLI function in src/cli.py to handle user input and call repository
- [X] T033 [US5] Add "Toggle Task Status" option to main menu in src/cli.py
- [X] T034 [US5] Add input validation for task ID in src/cli.py
- [X] T035 [US5] Implement error handling for non-existent task IDs in src/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Add comprehensive docstrings to all functions and classes
- [X] T037 [P] Add type hints to all function signatures
- [X] T038 Add graceful exit functionality to the main menu
- [X] T039 Implement consistent error messaging across all operations
- [X] T040 Add input sanitization for user-provided text
- [X] T041 [P] Update README.md with complete usage instructions and demo transcript
- [X] T042 Test all 5 features with edge cases (invalid ID, empty list, long input)
- [X] T043 Verify application runs without crashes during normal usage
- [X] T044 Confirm code traces to spec versions and follows constitution principles

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement create_task function in src/repository.py with auto-ID assignment"
Task: "Implement add_task CLI function in src/cli.py to handle user input and call repository"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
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