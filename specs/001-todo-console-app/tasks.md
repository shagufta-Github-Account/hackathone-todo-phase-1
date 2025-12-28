# Tasks: Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Manual validation via console interaction (tests optional per constitution)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python 3.13+ project with standard library
- [X] T003 [P] Configure project for Python 3.13+ (pyproject.toml or .python-version)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task model with validation in src/models/task.py
- [X] T005 Create TaskManager class skeleton in src/services/task_manager.py
- [X] T006 Configure error handling patterns in src/services/task_manager.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to create tasks with title and optional description

**Independent Test**: Add a task and verify it exists with correct attributes

### Implementation for User Story 1

- [X] T007 [US1] Implement add_task() method in src/services/task_manager.py (depends on T004)
- [X] T008 [US1] Add ID generation logic (incremental counter) in src/services/task_manager.py
- [X] T009 [US1] Add title validation in src/services/task_manager.py
- [X] T010 [US1] Add undo history tracking for add_task in src/services/task_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Display all tasks with ID, title, description, and completion status

**Independent Test**: Add multiple tasks and view them in readable format

### Implementation for User Story 2

- [X] T011 [US2] Implement get_all_tasks() method in src/services/task_manager.py
- [X] T012 [US2] Implement display formatting for tasks in src/cli/menu.py
- [X] T013 [US2] Handle empty task list display in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P2)

**Goal**: Modify task title and/or description by task ID

**Independent Test**: Create a task, update its attributes, verify changes persist

### Implementation for User Story 3

- [X] T014 [US3] Implement update_task() method in src/services/task_manager.py
- [X] T015 [US3] Add task ID validation in src/services/task_manager.py
- [X] T016 [US3] Add undo history tracking for update_task in src/services/task_manager.py
- [X] T017 [US3] Implement update input collection in src/cli/menu.py

**Checkpoint**: User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Remove a task from the task list by task ID

**Independent Test**: Create multiple tasks, delete one, verify it's removed while others remain

### Implementation for User Story 4

- [X] T018 [US4] Implement delete_task() method in src/services/task_manager.py
- [X] T019 [US4] Add error handling for non-existent task ID in src/services/task_manager.py
- [X] T020 [US4] Add undo history tracking for delete_task (save deleted state) in src/services/task_manager.py
- [X] T021 [US4] Implement delete input collection in src/cli/menu.py

**Checkpoint**: User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete (Priority: P2)

**Goal**: Mark a task as completed by task ID

**Independent Test**: Create a task, mark it complete, verify status changes

### Implementation for User Story 5

- [X] T022 [US5] Implement mark_complete() method in src/services/task_manager.py
- [X] T023 [US5] Add undo history tracking for mark_complete in src/services/task_manager.py
- [X] T024 [US5] Implement mark_complete input collection in src/cli/menu.py
- [X] T025 [US5] Update display format to show completion status ([ ] or [x]) in src/cli/menu.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: CLI Integration & Undo (Cross-Cutting)

**Purpose**: Integrate all features through console interface and add undo functionality

- [X] T026 [P] Create CLI menu loop in src/cli/menu.py
- [X] T027 [P] Add menu display function in src/cli/menu.py
- [X] T028 [P] Add input collection and command dispatch in src/cli/menu.py
- [X] T029 Implement undo() method in src/services/task_manager.py
- [X] T030 Implement undo command in CLI menu (option 6) in src/cli/menu.py
- [X] T031 Add exit command in CLI menu (option 7) in src/cli/menu.py
- [X] T032 Create application entry point in src/main.py

**Checkpoint**: Full application should be functional

---

## Phase 9: Polish & Validation

**Purpose**: Final improvements and validation against requirements

- [X] T033 Add error message display in src/cli/menu.py (clear, actionable messages)
- [X] T034 Validate all operations meet performance targets (< 3 seconds for view, < 5 seconds for others)
- [X] T035 Manual validation testing per quickstart.md guide
- [X] T036 Validate reversibility (undo all operation types)
- [X] T037 Validate data is not persisted (exit and restart, tasks should be gone)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2)
- **CLI Integration (Phase 8)**: Depends on all desired user stories being complete
- **Polish (Phase 9)**: Depends on Phase 8 completion

### User Story Dependencies

- **User Story 1 (P1 - Add Task)**: Depends on Foundational - No dependencies on other stories
- **User Story 2 (P1 - View Tasks)**: Depends on Foundational - Integrates with US1 but independently testable
- **User Story 3 (P2 - Update Task)**: Depends on Foundational - Works with tasks from US1
- **User Story 4 (P2 - Delete Task)**: Depends on Foundational - Works with tasks from US1
- **User Story 5 (P2 - Mark Complete)**: Depends on Foundational - Works with tasks from US1

### Within Each User Story

- Models/Services before CLI
- Core implementation before undo/history tracking
- Story complete before moving to next priority

### Parallel Opportunities

- T003 can run in parallel with Setup tasks
- T012, T013 (display formatting) can run in parallel with other user stories after Foundational
- CLI menu functions (T027, T028, T031) can be developed in parallel

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Tasks)
5. **STOP and VALIDATE**: Test adding and viewing tasks independently
6. Deploy/demo if ready

### Full Implementation

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently (MVP core)
3. Add User Story 2 → Test independently → MVP!
4. Add User Story 3 → Test independently
5. Add User Story 4 → Test independently
6. Add User Story 5 → Test independently
7. Add CLI Integration & Undo (Phase 8)
8. Polish & Validate (Phase 9)
9. Each story adds value without breaking previous stories

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Tests are OPTIONAL per constitution - manual validation through console interaction is primary
- All operations MUST be reversible (undo requirement from constitution)
