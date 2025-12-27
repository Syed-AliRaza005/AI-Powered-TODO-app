# Tasks: File-Based Persistent Storage

**Feature**: 002-file-storage
**Branch**: 002-file-storage

## Implementation Tasks

### Phase 1: Add File Storage to Repository

- [ ] T001 Add import statements (json, pathlib, datetime) to src/repository.py
- [ ] T002 Add _get_storage_path() method in src/repository.py to return Path to ~/.todo-cli/tasks.json
- [ ] T003 Create ~/.todo-cli directory in _get_storage_path() if it doesn't exist
- [ ] T004 Add _load_from_file() method in src/repository.py to load JSON on startup
- [ ] T005 Handle FileNotFoundError in _load_from_file() - create empty storage
- [ ] T006 Handle JSONDecodeError in _load_from_file() - backup corrupted file, start fresh
- [ ] T007 Parse JSON and reconstruct Task objects with datetime conversion in _load_from_file()
- [ ] T008 Restore _next_id from JSON in _load_from_file()
- [ ] T009 Add _save_to_file() method in src/repository.py to write tasks as JSON
- [ ] T010 Convert Task objects to dict with datetime.isoformat() in _save_to_file()
- [ ] T011 Use atomic write pattern (temp file + rename) in _save_to_file()
- [ ] T012 Handle permission/disk errors in _save_to_file() with try/except
- [ ] T013 Call _load_from_file() in __init__() method
- [ ] T014 Call _save_to_file() at end of add() method
- [ ] T015 Call _save_to_file() at end of update() method
- [ ] T016 Call _save_to_file() at end of delete() method
- [ ] T017 Call _save_to_file() at end of toggle_completion() method

### Phase 2: Update CLI to Show Storage Path

- [ ] T018 Add storage path display in cmd_help() method in src/main.py
- [ ] T019 Show storage path message on first startup in src/main.py

### Phase 3: Testing

- [ ] T020 Test: Create task, restart app, verify task persists
- [ ] T021 Test: Add 3 tasks, exit, restart, verify all 3 tasks present
- [ ] T022 Test: Update task, restart, verify update persisted
- [ ] T023 Test: Delete task, restart, verify deletion persisted
- [ ] T024 Test: Toggle completion, restart, verify status persisted
- [ ] T025 Test: Delete storage file manually, restart app, verify creates new file
- [ ] T026 Test: Corrupt storage file, restart app, verify backup created and app works
- [ ] T027 Manual test: Complete workflow with restarts

---

**Total**: 27 tasks
**Estimated Time**: 30-45 minutes
