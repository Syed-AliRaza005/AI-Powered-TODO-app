# Tasks: In-Memory Todo CLI Application

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: This feature follows Test-First Development (TDD) per constitution. All test tasks are REQUIRED and must FAIL before implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Python modules: `src/models.py`, `src/repository.py`, `src/main.py`
- Tests: `tests/unit/`, `tests/integration/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Initialize UV project with `uv init` in todo-cli-app/ directory
- [ ] T002 Add Rich dependency with `uv add rich`
- [ ] T003 [P] Add dev dependencies with `uv add --dev pytest pytest-cov mypy ruff`
- [ ] T004 [P] Create src/ directory and src/__init__.py
- [ ] T005 [P] Create tests/unit/ directory structure with __init__.py files
- [ ] T006 [P] Create tests/integration/ directory structure with __init__.py files
- [ ] T007 [P] Configure pyproject.toml with ruff settings (line-length=100, target-version=py313)
- [ ] T008 [P] Configure pyproject.toml with mypy settings (strict=true)
- [ ] T009 [P] Configure pyproject.toml with pytest settings (testpaths=["tests"])
- [ ] T010 [P] Create .python-version file with "3.13"
- [ ] T011 [P] Create .gitignore with __pycache__, .pytest_cache, .mypy_cache, .coverage

**Checkpoint**: Project structure initialized, ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core models and exceptions that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T012 Create empty src/models.py file
- [ ] T013 Create empty src/repository.py file
- [ ] T014 Create empty src/main.py file
- [ ] T015 Write failing test for Task dataclass instantiation in tests/unit/test_models.py
- [ ] T016 Write failing test for Task default values in tests/unit/test_models.py
- [ ] T017 Write failing test for Task status_indicator property in tests/unit/test_models.py
- [ ] T018 Write failing test for Task status_color property in tests/unit/test_models.py
- [ ] T019 Implement Task dataclass with all fields in src/models.py (id, title, description, is_completed, created_at)
- [ ] T020 [P] Implement status_indicator property in src/models.py (returns "[ ]" or "[X]")
- [ ] T021 [P] Implement status_color property in src/models.py (returns "default" or "green")
- [ ] T022 Run tests for models - verify all tests pass
- [ ] T023 Define custom exception classes in src/repository.py (TodoError, ValidationError, TaskNotFoundError)

**Checkpoint**: Foundation ready - Task model complete, exceptions defined. User story implementation can now begin in parallel.

---

## Phase 3: User Story 1 - Create Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create new tasks with title and description

**Independent Test**: Launch CLI, create a task with title "Buy groceries" and description "Milk, eggs", verify task is created with ID 1 and confirmation message displayed

### Tests for User Story 1 (TDD - Write FIRST, ensure FAIL)

> **CRITICAL: Write these tests FIRST, ensure they FAIL before implementation (T024-T032)**

- [ ] T024 [P] [US1] Write failing test: TaskRepository add() creates task with valid title in tests/unit/test_repository.py
- [ ] T025 [P] [US1] Write failing test: TaskRepository add() raises ValidationError for empty title in tests/unit/test_repository.py
- [ ] T026 [P] [US1] Write failing test: TaskRepository add() raises ValidationError for whitespace-only title in tests/unit/test_repository.py
- [ ] T027 [P] [US1] Write failing test: TaskRepository add() auto-increments ID correctly in tests/unit/test_repository.py
- [ ] T028 [P] [US1] Write failing test: TaskRepository add() handles optional description in tests/unit/test_repository.py
- [ ] T029 [P] [US1] Write failing test: CLI add command prompts for title and description in tests/integration/test_cli.py
- [ ] T030 [P] [US1] Write failing test: CLI add command displays success message with task ID in tests/integration/test_cli.py
- [ ] T031 [P] [US1] Write failing test: CLI add command shows validation error for empty title in tests/integration/test_cli.py
- [ ] T032 [P] [US1] Write failing test: CLI add command creates task with description in tests/integration/test_cli.py

### Implementation for User Story 1

- [ ] T033 [US1] Implement TaskRepository.__init__() with _tasks dict and _next_id counter in src/repository.py
- [ ] T034 [US1] Implement TaskRepository._validate_title() helper method in src/repository.py
- [ ] T035 [US1] Implement TaskRepository.add() method with validation and ID assignment in src/repository.py
- [ ] T036 [US1] Run unit tests for add() - verify all tests pass (T024-T028)
- [ ] T037 [US1] Implement TodoCLI class with __init__() and repo initialization in src/main.py
- [ ] T038 [US1] Implement TodoCLI.cmd_add() command handler with prompts in src/main.py
- [ ] T039 [US1] Implement TodoCLI command routing in execute_command() in src/main.py
- [ ] T040 [US1] Add error handling for ValidationError in cmd_add() in src/main.py
- [ ] T041 [US1] Add Rich console success message formatting in cmd_add() in src/main.py
- [ ] T042 [US1] Run integration tests for add command - verify all tests pass (T029-T032)
- [ ] T043 [US1] Manual test: Launch CLI, create task "Test Task", verify confirmation message

**Checkpoint**: User Story 1 complete - Users can create tasks with validation and confirmation

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see a list of all tasks with status indicators

**Independent Test**: Create 3 tasks (mark 1 complete), run list command, verify table displays all 3 tasks with correct status indicators ([ ] for incomplete, [X] for complete)

### Tests for User Story 2 (TDD - Write FIRST, ensure FAIL)

- [ ] T044 [P] [US2] Write failing test: TaskRepository get_all() returns empty list when no tasks in tests/unit/test_repository.py
- [ ] T045 [P] [US2] Write failing test: TaskRepository get_all() returns all tasks sorted by ID in tests/unit/test_repository.py
- [ ] T046 [P] [US2] Write failing test: TaskRepository get_all() maintains order after deletions in tests/unit/test_repository.py
- [ ] T047 [P] [US2] Write failing test: CLI list command displays tasks in Rich table format in tests/integration/test_cli.py
- [ ] T048 [P] [US2] Write failing test: CLI list command shows "No tasks found" when empty in tests/integration/test_cli.py
- [ ] T049 [P] [US2] Write failing test: CLI list command displays status indicators correctly in tests/integration/test_cli.py

### Implementation for User Story 2

- [ ] T050 [US2] Implement TaskRepository.get_all() method returning sorted list in src/repository.py
- [ ] T051 [US2] Run unit tests for get_all() - verify all tests pass (T044-T046)
- [ ] T052 [US2] Implement TodoCLI.cmd_list() command handler in src/main.py
- [ ] T053 [US2] Create Rich Table with columns (Status, ID, Title, Description) in cmd_list() in src/main.py
- [ ] T054 [US2] Add row rendering with status indicators and color coding in cmd_list() in src/main.py
- [ ] T055 [US2] Add empty state message "No tasks found" in cmd_list() in src/main.py
- [ ] T056 [US2] Add task count summary at bottom of table in cmd_list() in src/main.py
- [ ] T057 [US2] Run integration tests for list command - verify all tests pass (T047-T049)
- [ ] T058 [US2] Manual test: Create tasks, run list, verify table formatting and status indicators

**Checkpoint**: User Story 2 complete - Users can view all tasks in formatted table

---

## Phase 5: User Story 3 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status

**Independent Test**: Create task with ID 1, run done command with ID 1, verify status changes to [X], run done again, verify status changes back to [ ]

### Tests for User Story 3 (TDD - Write FIRST, ensure FAIL)

- [ ] T059 [P] [US3] Write failing test: TaskRepository toggle_completion() flips False to True in tests/unit/test_repository.py
- [ ] T060 [P] [US3] Write failing test: TaskRepository toggle_completion() flips True to False in tests/unit/test_repository.py
- [ ] T061 [P] [US3] Write failing test: TaskRepository toggle_completion() raises TaskNotFoundError for invalid ID in tests/unit/test_repository.py
- [ ] T062 [P] [US3] Write failing test: CLI done command prompts for ID and toggles status in tests/integration/test_cli.py
- [ ] T063 [P] [US3] Write failing test: CLI done command shows error for non-existent ID in tests/integration/test_cli.py
- [ ] T064 [P] [US3] Write failing test: CLI done command shows error for non-numeric ID in tests/integration/test_cli.py

### Implementation for User Story 3

- [ ] T065 [US3] Implement TaskRepository.get_by_id() helper method in src/repository.py
- [ ] T066 [US3] Implement TaskRepository.toggle_completion() method in src/repository.py
- [ ] T067 [US3] Run unit tests for toggle_completion() - verify all tests pass (T059-T061)
- [ ] T068 [US3] Implement TodoCLI.validate_id_input() helper method in src/main.py
- [ ] T069 [US3] Implement TodoCLI.cmd_done() command handler with ID prompt in src/main.py
- [ ] T070 [US3] Add error handling for InvalidInputError and TaskNotFoundError in cmd_done() in src/main.py
- [ ] T071 [US3] Add success message with new status display in cmd_done() in src/main.py
- [ ] T072 [US3] Run integration tests for done command - verify all tests pass (T062-T064)
- [ ] T073 [US3] Manual test: Create task, toggle completion twice, verify status changes

**Checkpoint**: User Story 3 complete - Users can toggle task completion status

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Users can modify task title and/or description

**Independent Test**: Create task with title "Original", run update command to change title to "Updated", verify title changes when listing tasks

### Tests for User Story 4 (TDD - Write FIRST, ensure FAIL)

- [ ] T074 [P] [US4] Write failing test: TaskRepository update() updates title only in tests/unit/test_repository.py
- [ ] T075 [P] [US4] Write failing test: TaskRepository update() updates description only in tests/unit/test_repository.py
- [ ] T076 [P] [US4] Write failing test: TaskRepository update() updates both fields in tests/unit/test_repository.py
- [ ] T077 [P] [US4] Write failing test: TaskRepository update() raises ValidationError for empty title in tests/unit/test_repository.py
- [ ] T078 [P] [US4] Write failing test: TaskRepository update() raises TaskNotFoundError for invalid ID in tests/unit/test_repository.py
- [ ] T079 [P] [US4] Write failing test: TaskRepository update() preserves unspecified fields (None=keep current) in tests/unit/test_repository.py
- [ ] T080 [P] [US4] Write failing test: CLI update command prompts for ID, title, description in tests/integration/test_cli.py
- [ ] T081 [P] [US4] Write failing test: CLI update command allows Enter to keep current values in tests/integration/test_cli.py
- [ ] T082 [P] [US4] Write failing test: CLI update command shows error for invalid ID in tests/integration/test_cli.py

### Implementation for User Story 4

- [ ] T083 [US4] Implement TaskRepository.update() method with partial update logic in src/repository.py
- [ ] T084 [US4] Run unit tests for update() - verify all tests pass (T074-T079)
- [ ] T085 [US4] Implement TodoCLI.cmd_update() command handler with prompts in src/main.py
- [ ] T086 [US4] Add logic to handle None/Enter for "keep current value" in cmd_update() in src/main.py
- [ ] T087 [US4] Add error handling for ValidationError and TaskNotFoundError in cmd_update() in src/main.py
- [ ] T088 [US4] Add success message with updated task display in cmd_update() in src/main.py
- [ ] T089 [US4] Run integration tests for update command - verify all tests pass (T080-T082)
- [ ] T090 [US4] Manual test: Create task, update title only, update description only, verify changes

**Checkpoint**: User Story 4 complete - Users can update task details

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Users can remove tasks from the list

**Independent Test**: Create 3 tasks, delete task ID 2, verify list shows only tasks 1 and 3

### Tests for User Story 5 (TDD - Write FIRST, ensure FAIL)

- [ ] T091 [P] [US5] Write failing test: TaskRepository delete() removes task from storage in tests/unit/test_repository.py
- [ ] T092 [P] [US5] Write failing test: TaskRepository delete() raises TaskNotFoundError for invalid ID in tests/unit/test_repository.py
- [ ] T093 [P] [US5] Write failing test: TaskRepository delete() does not affect other tasks in tests/unit/test_repository.py
- [ ] T094 [P] [US5] Write failing test: TaskRepository delete() does not reuse deleted IDs in tests/unit/test_repository.py
- [ ] T095 [P] [US5] Write failing test: CLI delete command prompts for ID and confirmation in tests/integration/test_cli.py
- [ ] T096 [P] [US5] Write failing test: CLI delete command cancels on "no" confirmation in tests/integration/test_cli.py
- [ ] T097 [P] [US5] Write failing test: CLI delete command shows error for invalid ID in tests/integration/test_cli.py

### Implementation for User Story 5

- [ ] T098 [US5] Implement TaskRepository.delete() method in src/repository.py
- [ ] T099 [US5] Run unit tests for delete() - verify all tests pass (T091-T094)
- [ ] T100 [US5] Implement TodoCLI.cmd_delete() command handler with ID prompt in src/main.py
- [ ] T101 [US5] Add confirmation prompt (yes/no) before deletion in cmd_delete() in src/main.py
- [ ] T102 [US5] Add logic to cancel deletion on "no" response in cmd_delete() in src/main.py
- [ ] T103 [US5] Add error handling for TaskNotFoundError in cmd_delete() in src/main.py
- [ ] T104 [US5] Add success message for deletion in cmd_delete() in src/main.py
- [ ] T105 [US5] Run integration tests for delete command - verify all tests pass (T095-T097)
- [ ] T106 [US5] Manual test: Create tasks, delete middle task, verify remaining tasks unchanged

**Checkpoint**: User Story 5 complete - Users can delete tasks

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Core CLI functionality, documentation, and final quality checks

- [ ] T107 [P] Implement TodoCLI.display_banner() with Rich Panel in src/main.py
- [ ] T108 [P] Implement TodoCLI.run() main loop with command prompt in src/main.py
- [ ] T109 [P] Implement TodoCLI.cmd_help() with command documentation in src/main.py
- [ ] T110 [P] Implement TodoCLI.cmd_exit() with goodbye message in src/main.py
- [ ] T111 [P] Implement TodoCLI.cmd_unknown() for invalid commands in src/main.py
- [ ] T112 [P] Implement TodoCLI.handle_interrupt() for Ctrl+C handling in src/main.py
- [ ] T113 [P] Add __main__ entry point to src/main.py
- [ ] T114 Write README.md with installation, usage, and examples
- [ ] T115 [P] Add docstrings to all public methods in src/models.py
- [ ] T116 [P] Add docstrings to all public methods in src/repository.py
- [ ] T117 [P] Add docstrings to all public methods in src/main.py
- [ ] T118 Run full test suite with `uv run pytest tests/ --cov=src --cov-report=term-missing`
- [ ] T119 Verify code coverage >90%
- [ ] T120 [P] Run mypy type checking with `uv run mypy src/`
- [ ] T121 [P] Run ruff linting with `uv run ruff check src/`
- [ ] T122 [P] Run ruff formatting with `uv run ruff format src/`
- [ ] T123 Fix any issues found by type checking or linting
- [ ] T124 Performance test: Measure startup time (target <2 seconds)
- [ ] T125 Performance test: Create 1000 tasks and verify operations <1 second
- [ ] T126 Manual end-to-end test: Complete workflow (add → list → update → done → delete → exit)
- [ ] T127 Verify all acceptance scenarios from spec.md work correctly
- [ ] T128 Run quickstart.md validation (follow setup guide)

**Checkpoint**: Application complete, tested, documented, and production-ready

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - US1 (Create Tasks): Can start after Foundational - No dependencies on other stories
  - US2 (View Tasks): Can start after Foundational - No dependencies on other stories (independent)
  - US3 (Toggle Status): Can start after Foundational - No dependencies on other stories (independent)
  - US4 (Update Tasks): Can start after Foundational - No dependencies on other stories (independent)
  - US5 (Delete Tasks): Can start after Foundational - No dependencies on other stories (independent)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

**CRITICAL**: All user stories are INDEPENDENT - they can be implemented in parallel once Foundational phase is complete

- **User Story 1 (P1)**: Foundational → US1 (no other dependencies)
- **User Story 2 (P1)**: Foundational → US2 (no other dependencies)
- **User Story 3 (P2)**: Foundational → US3 (no other dependencies)
- **User Story 4 (P2)**: Foundational → US4 (no other dependencies)
- **User Story 5 (P3)**: Foundational → US5 (no other dependencies)

### Within Each User Story

1. **Tests FIRST**: Write all failing tests before any implementation (TDD Red phase)
2. **Models**: Task model (in Foundational, shared across stories)
3. **Repository methods**: Implement repository method for the story
4. **CLI handlers**: Implement CLI command handler
5. **Integration**: Connect components and verify tests pass (TDD Green phase)
6. **Manual test**: Verify story works end-to-end

### Parallel Opportunities

**Setup Phase (Phase 1)**:
- Tasks T003-T011 can all run in parallel (different config files)

**Foundational Phase (Phase 2)**:
- Tasks T015-T018 (model tests) can run in parallel
- Tasks T020-T021 (model properties) can run in parallel after T019

**Within Each User Story**:
- All test writing tasks (marked [P]) can run in parallel
- Repository and CLI implementation must be sequential (repository first)

**Across User Stories**:
- Once Foundational completes, ALL user stories (US1-US5) can be implemented in parallel by different developers
- Example: Developer A works on US1 while Developer B works on US2

---

## Parallel Example: User Story 1 (Create Tasks)

```bash
# Step 1: Write all tests in parallel (T024-T032)
Task: "Write failing test: TaskRepository add() creates task with valid title"
Task: "Write failing test: TaskRepository add() raises ValidationError for empty title"
Task: "Write failing test: TaskRepository add() handles optional description"
Task: "Write failing test: CLI add command prompts for title and description"
Task: "Write failing test: CLI add command displays success message"

# Step 2: Verify all tests FAIL (RED phase)

# Step 3: Implement repository method (T033-T035, sequential)

# Step 4: Verify repository tests PASS (T036)

# Step 5: Implement CLI handler (T037-T041, sequential)

# Step 6: Verify all tests PASS (T042, GREEN phase)

# Step 7: Manual validation (T043)
```

---

## Parallel Example: Multiple User Stories

```bash
# After Foundational Phase completes:

# Developer A works on User Story 1 (Create Tasks):
Phase 3: Tasks T024-T043

# Developer B works on User Story 2 (View Tasks) IN PARALLEL:
Phase 4: Tasks T044-T058

# Developer C works on User Story 3 (Toggle Status) IN PARALLEL:
Phase 5: Tasks T059-T073

# All three stories complete independently without conflicts
```

---

## Implementation Strategy

### MVP First (User Story 1 + User Story 2 Only)

This provides immediate value with minimal scope:

1. ✅ Complete Phase 1: Setup (T001-T011)
2. ✅ Complete Phase 2: Foundational (T012-T023) - CRITICAL
3. ✅ Complete Phase 3: User Story 1 - Create Tasks (T024-T043)
4. ✅ Complete Phase 4: User Story 2 - View Tasks (T044-T058)
5. **STOP and VALIDATE**: Users can create and view tasks
6. **Deploy/Demo**: MVP is functional!

**MVP Validation**: Users can add tasks and see them in a list. This is the minimum viable product.

### Incremental Delivery (Recommended)

1. ✅ Setup + Foundational (T001-T023) → Foundation ready
2. ✅ Add User Story 1 + 2 (T024-T058) → MVP deployed (create & view tasks)
3. ✅ Add User Story 3 (T059-T073) → Version 1.1 deployed (+ toggle completion)
4. ✅ Add User Story 4 (T074-T090) → Version 1.2 deployed (+ update tasks)
5. ✅ Add User Story 5 (T091-T106) → Version 1.3 deployed (+ delete tasks)
6. ✅ Polish (T107-T128) → Version 1.4 production release

Each increment adds value without breaking previous functionality.

### Parallel Team Strategy

With 3 developers after Foundational phase:

1. ✅ All developers complete Setup + Foundational together (T001-T023)
2. ✅ Once Foundational done:
   - **Developer A**: User Story 1 (T024-T043)
   - **Developer B**: User Story 2 (T044-T058)
   - **Developer C**: User Story 3 (T059-T073)
3. ✅ Each developer completes their story independently
4. ✅ Stories integrate without conflicts (different methods, no shared state)
5. ✅ Rotate: Developer A takes US4, B takes US5, C starts Polish

---

## Task Summary

**Total Tasks**: 128

**Tasks per Phase**:
- Phase 1 (Setup): 11 tasks
- Phase 2 (Foundational): 12 tasks
- Phase 3 (US1 - Create Tasks): 20 tasks (9 tests + 11 implementation)
- Phase 4 (US2 - View Tasks): 15 tasks (6 tests + 9 implementation)
- Phase 5 (US3 - Toggle Status): 15 tasks (6 tests + 9 implementation)
- Phase 6 (US4 - Update Tasks): 17 tasks (9 tests + 8 implementation)
- Phase 7 (US5 - Delete Tasks): 16 tasks (7 tests + 9 implementation)
- Phase 8 (Polish): 22 tasks

**Parallel Opportunities**: 52 tasks marked [P] can run in parallel
**Independent User Stories**: 5 stories can be worked on simultaneously after Foundational phase

**MVP Scope (User Story 1 + 2)**: 58 tasks (Setup + Foundational + US1 + US2)
**Full Feature**: 128 tasks

---

## Notes

- ✅ All tasks follow checklist format: `- [ ] [ID] [P?] [Story?] Description with file path`
- ✅ [P] tasks = different files, no dependencies
- ✅ [Story] label maps task to specific user story (US1-US5)
- ✅ Each user story is independently completable and testable
- ✅ TDD workflow: Write tests FIRST (RED), implement (GREEN), verify all pass
- ✅ Commit after each logical group of tasks
- ✅ Stop at any checkpoint to validate story independently
- ✅ All file paths specified explicitly
- ⚠️ CRITICAL: Run tests and verify they FAIL before implementing (TDD Red phase)
- ⚠️ CRITICAL: Complete Foundational phase before ANY user story work
- 🎯 MVP = Setup + Foundational + US1 + US2 (58 tasks total)
