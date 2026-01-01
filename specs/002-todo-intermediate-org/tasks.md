# Tasks: Todo App – Intermediate Level (Organization & Usability)

**Input**: Design documents from `/specs/002-todo-intermediate-org/`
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

- [X] T001 Update existing models.py to extend Task dataclass with due_date, priority, and tags attributes
- [X] T002 Update existing repository.py to extend with search, filter, and sort functionality
- [X] T003 [P] Update existing cli.py to extend with new commands for search, filter, sort
- [X] T004 Update existing main.py to integrate new features into menu system
- [X] T005 Update README.md with new Intermediate features and demo

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Extend Task dataclass in src/models.py with due_date, priority, and tags attributes
- [X] T007 Implement date validation utilities in src/utils.py for due date handling
- [X] T008 Update TaskRepository class in src/repository.py with search functionality
- [X] T009 Update TaskRepository class in src/repository.py with filter functionality
- [X] T010 Update TaskRepository class in src/repository.py with sort functionality

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Due Dates to Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add optional due dates to tasks in YYYY-MM-DD format with proper validation

**Independent Test**: Can successfully add a task with a due date in YYYY-MM-DD format, and verify that the due date is displayed when viewing the task.

### Implementation for User Story 1

- [X] T011 [US1] Update create_task function in src/repository.py to accept and validate due_date parameter
- [X] T012 [US1] Update add_task CLI function in src/cli.py to handle due date input and validation
- [X] T013 [US1] Add due date validation to input handling in src/cli.py
- [X] T014 [US1] Update error handling for invalid date formats in src/cli.py
- [X] T015 [US1] Test due date functionality with valid and invalid inputs

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Assign Priorities and Tags (Priority: P1)

**Goal**: Enable users to assign priority levels (High/Medium/Low) and tags to tasks

**Independent Test**: Can successfully add a task with priority level and tags, and verify that these attributes are displayed when viewing the task.

### Implementation for User Story 2

- [X] T016 [US2] Update create_task function in src/repository.py to accept priority and tags parameters
- [X] T017 [US2] Update add_task CLI function in src/cli.py to handle priority input with validation
- [X] T018 [US2] Update add_task CLI function in src/cli.py to handle tags input
- [X] T019 [US2] Add priority validation to ensure only "High", "Medium", "Low" values are accepted
- [X] T020 [US2] Add tags parsing from user input in src/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search and Filter Tasks (Priority: P2)

**Goal**: Enable users to search and filter tasks by keyword, status, priority, or due date range

**Independent Test**: Can successfully search for tasks by keyword in title, description, or tags, and filter by status, priority, or due date range.

### Implementation for User Story 3

- [X] T021 [US3] Implement search_tasks function in src/repository.py to find tasks by keyword
- [X] T022 [US3] Implement filter_tasks function in src/repository.py to filter by criteria
- [X] T023 [US3] Create search_tasks CLI function in src/cli.py to handle search input
- [X] T024 [US3] Create filter_tasks CLI function in src/cli.py to handle filter input
- [X] T025 [US3] Add search and filter options to main menu in src/cli.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Sort Tasks (Priority: P2)

**Goal**: Enable users to sort tasks by due date, priority, title, or creation order

**Independent Test**: Can successfully sort tasks by different criteria (due date, priority, title, creation order) and verify that the list is properly ordered.

### Implementation for User Story 4

- [X] T026 [US4] Implement sort_tasks function in src/repository.py with multiple sort options
- [X] T027 [US4] Create sort_tasks CLI function in src/cli.py to handle sort input
- [X] T028 [US4] Add sort options to main menu in src/cli.py
- [X] T029 [US4] Implement different sort algorithms (by due date, priority, title, etc.)
- [X] T030 [US4] Test sorting functionality with various criteria

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Enhanced Task Display (Priority: P2)

**Goal**: Ensure the task list clearly displays all new attributes (due date, priority, tags) in a readable format

**Independent Test**: Can view the task list and see all new attributes (due date, priority, tags) displayed in a clear, readable format.

### Implementation for User Story 5

- [X] T031 [US5] Update list_tasks function in src/repository.py to return properly formatted tasks
- [X] T032 [US5] Update view_tasks CLI function in src/cli.py to display new attributes
- [X] T033 [US5] Format task display with new fields (due date, priority, tags) in src/cli.py
- [X] T034 [US5] Handle display of missing optional attributes gracefully in src/cli.py
- [X] T035 [US5] Test display with various combinations of attributes present/missing

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Add comprehensive docstrings to all new functions and classes
- [X] T037 [P] Add type hints to all new function signatures
- [X] T038 Update main menu with all new options (search, filter, sort)
- [X] T039 Implement consistent error messaging across all new operations
- [X] T040 Add input sanitization for user-provided text in all new features
- [X] T041 [P] Update README.md with complete usage instructions for all new features
- [X] T042 Test all new features with edge cases (invalid dates, empty searches, etc.)
- [X] T043 Verify all Basic Level features still work without regression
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
# Launch all components for User Story 1 together:
Task: "Update create_task function in src/repository.py to accept and validate due_date parameter"
Task: "Update add_task CLI function in src/cli.py to handle due date input and validation"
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