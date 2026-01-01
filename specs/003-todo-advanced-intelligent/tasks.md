# Tasks: Todo App – Advanced Level (Intelligent Features)

**Input**: Design documents from `/specs/003-todo-advanced-intelligent/`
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

- [X] T001 Create notifications.py module for browser/system notifications
- [X] T002 Update existing models.py to extend Task dataclass with due_datetime, recurrence_pattern, and last_generated attributes
- [X] T003 [P] Update existing repository.py to extend with recurrence engine and overdue checks
- [X] T004 Update existing cli.py to extend with new commands for recurring tasks and improved display
- [X] T005 Update existing main.py to integrate recurrence checks and notification triggers

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Extend Task dataclass in src/models.py with due_datetime, recurrence_pattern, and last_generated attributes
- [X] T007 Implement recurrence engine in src/repository.py to generate new task instances
- [X] T008 Implement overdue detection in src/repository.py for notification purposes
- [X] T009 Create notification system in src/notifications.py using webbrowser module
- [X] T010 Update Task validation to handle new datetime and recurrence fields

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Recurring Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create recurring tasks that automatically reschedule themselves (e.g., daily/weekly/monthly) so that they don't have to manually create repetitive tasks.

**Independent Test**: Can successfully create a recurring task with a specified frequency (daily/weekly/monthly), and verify that new instances are generated when the app starts or when the due date passes.

### Implementation for User Story 1

- [X] T011 [US1] Update create_task function in src/repository.py to accept and handle recurrence_pattern parameter
- [X] T012 [US1] Implement add_recurring_task CLI function in src/cli.py to handle recurrence input
- [X] T013 [US1] Add recurrence validation to input handling in src/cli.py
- [X] T014 [US1] Update error handling for invalid recurrence patterns in src/cli.py
- [X] T015 [US1] Test recurring task functionality with all supported frequencies

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Time-Based Reminders (Priority: P1)

**Goal**: Enable users to receive browser or system notifications for upcoming or overdue tasks so that they don't miss important deadlines.

**Independent Test**: Can successfully set up time-based reminders for tasks and receive browser or system notifications when tasks are upcoming or overdue.

### Implementation for User Story 2

- [X] T016 [US2] Implement send_notification function in src/notifications.py for browser notifications
- [X] T017 [US2] Update CLI to integrate notification triggers in src/cli.py
- [X] T018 [US2] Add notification scheduling logic in src/main.py
- [X] T019 [US2] Implement notification permission handling in src/notifications.py
- [X] T020 [US2] Test notification functionality for upcoming and overdue tasks

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Enhanced Due Dates with Time (Priority: P2)

**Goal**: Enable users to specify both date and time for task due dates (e.g., YYYY-MM-DD HH:MM) so that they can schedule tasks more precisely.

**Independent Test**: Can successfully add a task with a due date and time in the format YYYY-MM-DD HH:MM, and verify that the time is displayed and used for reminders.

### Implementation for User Story 3

- [X] T021 [US3] Update create_task function in src/repository.py to accept datetime parameter
- [X] T022 [US3] Update add_task CLI function in src/cli.py to handle datetime input
- [X] T023 [US3] Add datetime validation to input handling in src/cli.py
- [X] T024 [US3] Update error handling for invalid datetime formats in src/cli.py
- [X] T025 [US3] Test datetime functionality with various valid and invalid inputs

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Recurrence Configuration (Priority: P2)

**Goal**: Enable users to configure recurrence settings for tasks (e.g., daily, weekly, monthly) so that they can customize how often recurring tasks appear.

**Independent Test**: Can successfully configure recurrence settings for a task and verify that new instances are created according to the specified frequency.

### Implementation for User Story 4

- [X] T026 [US4] Implement recurrence configuration in src/models.py Task entity
- [X] T027 [US4] Update recurrence engine in src/repository.py to handle different patterns
- [X] T028 [US4] Create recurrence configuration CLI function in src/cli.py
- [X] T029 [US4] Add recurrence pattern validation in src/repository.py
- [X] T030 [US4] Test recurrence configuration with all supported patterns

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Overdue Task Highlighting (Priority: P2)

**Goal**: Ensure overdue tasks are visually highlighted in the list view so that users can quickly identify tasks that need immediate attention.

**Independent Test**: Can view the task list and clearly see which tasks are overdue through visual indicators.

### Implementation for User Story 5

- [X] T031 [US5] Update list_tasks function in src/repository.py to identify overdue tasks
- [X] T032 [US5] Update view_tasks CLI function in src/cli.py to display overdue indicators
- [X] T033 [US5] Format overdue task display with visual indicators in src/cli.py
- [X] T034 [US5] Handle display of overdue status in task list in src/cli.py
- [X] T035 [US5] Test overdue highlighting with various due date scenarios

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Add comprehensive docstrings to all new functions and classes
- [X] T037 [P] Add type hints to all new function signatures
- [X] T038 Update main menu with all new options (recurring tasks, notifications)
- [X] T039 Implement consistent error messaging across all new operations
- [X] T040 Add input sanitization for user-provided text in all new features
- [X] T041 [P] Update README.md with complete usage instructions for all new features
- [X] T042 Test all new features with edge cases (time zone changes, multiple recurrences, etc.)
- [X] T043 Verify all Basic and Intermediate Level features still work without regression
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
Task: "Update create_task function in src/repository.py to accept and handle recurrence_pattern parameter"
Task: "Implement add_recurring_task CLI function in src/cli.py to handle recurrence input"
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