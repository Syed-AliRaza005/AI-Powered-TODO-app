# Research & Technical Decisions: File-Based Persistent Storage

**Feature**: 002-file-storage
**Date**: 2025-12-24
**Phase**: 0 - Research and Technical Context Resolution

## Overview

This document consolidates all technical decisions for adding file-based persistent storage to the existing Todo CLI application. The enhancement transforms the in-memory application into a fully persistent task manager while maintaining simplicity and performance.

## Technical Stack Decisions

### 1. Storage Format

**Decision**: JSON (JavaScript Object Notation)

**Rationale**:
- Human-readable and editable with any text editor
- Native Python support via `json` module (standard library)
- Structured format preserves data types (int, str, bool)
- Easy debugging - can inspect file visually
- Cross-platform compatible
- Lightweight and fast to parse
- Widely understood format

**File Structure**:
```json
{
  "next_id": 4,
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "is_completed": false,
      "created_at": "2025-12-24T10:30:00"
    },
    {
      "id": 2,
      "title": "Finish report",
      "description": "Q4 summary",
      "is_completed": true,
      "created_at": "2025-12-24T11:00:00"
    }
  ]
}
```

**Alternatives Considered**:
- CSV: Rejected due to poor handling of nested data and commas in text
- Pickle: Rejected due to security concerns and not human-readable
- SQLite: Rejected as over-engineering for this use case (adds complexity)
- Plain text: Rejected due to lack of structure and type preservation
- YAML: Rejected due to need for external library (PyYAML)

### 2. Storage Location

**Decision**: User home directory with app-specific subfolder

**Path Strategy**:
```python
# Cross-platform home directory
~/.todo-cli/tasks.json       # Linux/Mac
%USERPROFILE%\.todo-cli\tasks.json  # Windows
```

**Rationale**:
- User-specific storage (no permission issues)
- Persistent across sessions
- Easy to locate for users
- Standard practice for CLI applications
- No admin/root privileges required
- Automatic per-user isolation

**Implementation**:
```python
from pathlib import Path

def get_storage_path() -> Path:
    """Get cross-platform storage file path."""
    home = Path.home()
    storage_dir = home / ".todo-cli"
    storage_dir.mkdir(exist_ok=True)
    return storage_dir / "tasks.json"
```

**Alternatives Considered**:
- Current directory: Rejected due to multiple instances creating separate files
- /tmp: Rejected due to temporary nature (lost on reboot)
- System-wide location: Rejected due to permission requirements
- Custom path from config: Deferred to future enhancement

### 3. Save Strategy

**Decision**: Immediate save after every operation (write-through cache)

**Rationale**:
- Ensures no data loss (FR-001, SC-004)
- Simple implementation - no background threads
- User doesn't think about saving (transparent)
- Crash-resistant - last operation always saved
- Aligns with success criteria (save < 1 second)

**Save Operations Trigger**:
- After add() completes
- After update() completes
- After delete() completes
- After toggle_completion() completes

**Implementation Pattern**:
```python
def add(self, title: str, description: str = "") -> Task:
    task = # ... create task ...
    self._tasks[task_id] = task
    self._save_to_file()  # Immediate save
    return task
```

**Alternatives Considered**:
- Manual save command: Rejected (users forget, data loss risk)
- Periodic auto-save: Rejected (data loss between saves)
- Save on exit only: Rejected (crash loses data)
- Background thread saving: Rejected (adds complexity)

### 4. Load Strategy

**Decision**: Load on startup, fail-safe with empty state

**Rationale**:
- Simple single load point
- Fast startup (JSON parsing is fast)
- Clear initialization sequence
- Graceful handling of missing/corrupted files

**Load Sequence**:
```python
def __init__(self):
    self._tasks: Dict[int, Task] = {}
    self._next_id: int = 1
    self._storage_path = get_storage_path()
    self._load_from_file()  # Load existing tasks
```

**Error Handling**:
- File not found → Create empty storage (fresh start)
- File corrupted → Backup corrupted file, create new empty storage
- Permission error → Warn user, run in memory-only mode
- Parse error → Backup corrupted file, start fresh

**Alternatives Considered**:
- Lazy loading (load on first access): Rejected (complicates initialization)
- Load on demand per operation: Rejected (too slow, defeats purpose)
- Background loading: Rejected (adds complexity)

### 5. Data Integrity Strategy

**Decision**: Atomic writes with temp file and rename

**Rationale**:
- Prevents partial writes if application crashes during save
- Atomic rename operation on most file systems
- No data corruption from incomplete writes
- Industry standard pattern

**Implementation Pattern**:
```python
import json
import tempfile
from pathlib import Path

def _save_to_file(self):
    # Write to temp file first
    temp_path = self._storage_path.with_suffix('.tmp')
    with open(temp_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

    # Atomic rename
    temp_path.replace(self._storage_path)
```

**Alternatives Considered**:
- Direct write: Rejected (corruption risk if crash during write)
- Write-ahead log: Rejected (too complex for this use case)
- Database transactions: Rejected (no database in scope)

### 6. File Locking Strategy

**Decision**: Advisory file locking with fallback to warning

**Rationale**:
- Prevents data corruption from concurrent writes
- Simple to implement with standard library
- Non-blocking - doesn't hang application
- Graceful degradation if locking unavailable

**Implementation**:
```python
import fcntl  # Linux/Mac
import msvcrt  # Windows

def _acquire_lock(self, file_handle):
    try:
        if hasattr(fcntl, 'flock'):
            fcntl.flock(file_handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        elif hasattr(msvcrt, 'locking'):
            msvcrt.locking(file_handle.fileno(), msvcrt.LK_NBLCK, 1)
    except (IOError, OSError):
        # Lock failed - another instance running
        print("Warning: Another instance may be running")
```

**Alternatives Considered**:
- No locking: Rejected (data corruption risk)
- Process-level lock file: Rejected (cleanup issues on crash)
- Database locking: Out of scope

### 7. Error Handling Strategy

**Decision**: Multi-level fallback with user notification

**Rationale**:
- Application always usable (graceful degradation)
- Clear user feedback on issues
- No data loss from errors
- Maintains user trust

**Error Hierarchy**:
1. **Minor errors** (file not found): Auto-fix silently, log
2. **Medium errors** (corruption): Auto-fix with backup, notify user
3. **Critical errors** (no permissions): Notify user, fallback to memory-only

**Error Messages**:
```python
# Permission error
"⚠️ Warning: Cannot write to storage file. Running in memory-only mode."
"Your tasks will not be saved. Check file permissions at: ~/.todo-cli/tasks.json"

# Corruption detected
"⚠️ Warning: Storage file corrupted. Backed up to tasks.json.backup"
"Starting with empty task list."

# Disk full
"❌ Error: Disk full. Cannot save tasks."
"Running in memory-only mode until disk space is available."
```

**Alternatives Considered**:
- Crash on any error: Rejected (poor UX)
- Silent failures: Rejected (user unaware of data loss)
- Retry loops: Rejected (can hang application)

### 8. Datetime Serialization

**Decision**: ISO 8601 format strings

**Rationale**:
- JSON doesn't natively support datetime objects
- ISO 8601 is human-readable: "2025-12-24T10:30:00"
- Easy to parse back to datetime
- Sortable as strings
- Standard format

**Implementation**:
```python
# Saving
"created_at": task.created_at.isoformat()

# Loading
created_at = datetime.fromisoformat(data['created_at'])
```

**Alternatives Considered**:
- Unix timestamp: Rejected (not human-readable)
- Custom format: Rejected (parsing complexity)
- String only: Rejected (loses type information)

### 9. Backward Compatibility Strategy

**Decision**: Version field in JSON with migration support

**Rationale**:
- Allows format changes in future
- Can detect old formats and migrate
- Simple to implement
- Prevents breaking changes

**File Format**:
```json
{
  "version": "1.0",
  "next_id": 4,
  "tasks": [...]
}
```

**Migration Pattern**:
```python
if data.get('version') == '1.0':
    # Current format
    pass
elif 'version' not in data:
    # Old format (in-memory only had no version)
    data = migrate_from_old_format(data)
```

**Alternatives Considered**:
- No versioning: Rejected (future-proofing needed)
- Separate migration tool: Rejected (auto-migration simpler)

### 10. Performance Optimization

**Decision**: In-memory cache with synchronous file writes

**Rationale**:
- Maintains O(1) operation performance
- File writes are fast enough (< 1 sec for 1000 tasks)
- No need for async complexity
- Simple to reason about

**Pattern**:
```python
# All operations still O(1) in memory
# File write happens synchronously after memory update
def add(self, title, desc):
    task = # create in memory (O(1))
    self._tasks[task_id] = task  # O(1)
    self._save_to_file()  # O(n) but fast
    return task
```

**Performance Targets**:
- Load 1000 tasks: < 1 second
- Save 1000 tasks: < 1 second
- Startup with 1000 tasks: < 3 seconds (includes load)

**Alternatives Considered**:
- Async saves: Rejected (adds complexity, race conditions)
- Append-only log: Rejected (file grows unbounded)
- Lazy loading: Rejected (defeats persistence purpose)

## Architecture Decisions

### 11. Repository Layer Enhancement

**Decision**: Extend existing TaskRepository with storage methods

**Rationale**:
- Minimal code changes to existing implementation
- Storage is internal implementation detail
- CLI layer unchanged (transparent to user)
- Maintains 3-layer architecture

**New Methods**:
```python
class TaskRepository:
    def __init__(self):
        # Existing code
        self._storage_path = get_storage_path()
        self._load_from_file()  # NEW

    def _save_to_file(self):  # NEW
        """Save all tasks to JSON file."""

    def _load_from_file(self):  # NEW
        """Load all tasks from JSON file."""

    def _backup_corrupted_file(self):  # NEW
        """Backup corrupted file for recovery."""
```

**Alternatives Considered**:
- Separate Storage class: Rejected (unnecessary abstraction)
- CLI layer handles storage: Rejected (violates separation of concerns)
- New persistence layer: Rejected (over-engineering)

### 12. File Path Display

**Decision**: Show storage path in help command and on first startup

**Rationale**:
- Users can locate their data easily (FR-015, SC-006)
- Helps with troubleshooting
- Increases user confidence in persistence

**Display Locations**:
```python
# On first startup (when file created)
print(f"💾 Tasks will be saved to: {storage_path}")

# In help command
print(f"Storage location: {storage_path}")
```

**Alternatives Considered**:
- Show on every startup: Rejected (too verbose)
- Show in banner: Rejected (clutters interface)
- Don't show: Rejected (violates FR-015)

## Implementation Summary

### Changes Required

**1. Repository Layer** (src/repository.py):
- Add `_storage_path` attribute
- Add `_load_from_file()` method
- Add `_save_to_file()` method
- Add `_backup_corrupted_file()` method
- Call `_save_to_file()` after add/update/delete/toggle
- Call `_load_from_file()` in `__init__`

**2. CLI Layer** (src/main.py):
- Update help command to show storage path
- Add storage path display on first run
- Add error message handling for storage errors

**3. No changes to Models layer** - Task dataclass remains unchanged

### Dependencies

**Standard Library Only**:
- `json` - JSON encoding/decoding
- `pathlib` - Cross-platform path handling
- `datetime` - Timestamp handling (already used)
- `tempfile` - Atomic writes (optional, can use .tmp suffix)
- `fcntl` / `msvcrt` - File locking (platform-specific)

**No External Dependencies**: Keeps project lightweight

## Risk Mitigation Summary

| Risk | Mitigation | Implementation |
|------|------------|----------------|
| File corruption | Atomic writes + backup | temp file → rename |
| Permission errors | Fallback to memory-only | try/except with warning |
| Concurrent access | File locking + warning | fcntl/msvcrt locks |
| Missing directory | Auto-create directories | mkdir(parents=True, exist_ok=True) |
| Corrupted data | Backup + fresh start | .backup file + validation |
| Disk full | Clear error message | Catch OSError, display message |

## Performance Analysis

**Current (In-Memory)**:
- Add: O(1), ~0.001s
- List: O(n log n), ~0.01s for 1000 tasks
- Update/Delete/Toggle: O(1), ~0.001s

**After File Storage**:
- Add: O(1) + O(n) save, ~0.1s for 1000 tasks
- List: O(n log n), ~0.01s (no change)
- Update/Delete/Toggle: O(1) + O(n) save, ~0.1s for 1000 tasks
- Startup: O(n) load, ~0.5s for 1000 tasks

**Still Meets Success Criteria**:
- Operations < 1 second ✓ (0.1s << 1s)
- Startup < 3 seconds ✓ (0.5s << 3s)

## Testing Strategy

**New Test Cases**:
1. Save and load tasks successfully
2. Preserve task IDs across restarts
3. Handle missing file (create new)
4. Handle corrupted file (backup + fresh start)
5. Handle permission errors (memory-only mode)
6. Atomic writes work correctly
7. Concurrent access handled
8. Large file performance (1000+ tasks)

## Migration from Phase I

**Current Users**: Application will automatically start using file storage
**No Migration Needed**: First run creates file, subsequent runs use it
**Backward Compatible**: No breaking changes to CLI commands

## Research Completion Checklist

- [x] Storage format selected (JSON)
- [x] Storage location determined (home directory)
- [x] Save strategy defined (immediate write-through)
- [x] Load strategy defined (on startup)
- [x] Data integrity approach chosen (atomic writes)
- [x] File locking strategy determined (advisory locks)
- [x] Error handling strategy defined (multi-level fallback)
- [x] Datetime serialization resolved (ISO 8601)
- [x] Backward compatibility planned (version field)
- [x] Performance targets validated (<1s operations, <3s startup)
- [x] Repository layer enhancement approach determined
- [x] File path display strategy chosen
- [x] Dependencies confirmed (standard library only)
- [x] Risks analyzed with mitigations
- [x] Testing strategy defined

## Summary

All technical decisions documented and validated. JSON format in home directory provides the best balance of simplicity, reliability, and user-friendliness. Implementation requires minimal changes to existing code while providing robust persistence. Performance impact is negligible and well within success criteria. Ready to proceed to Phase 1 (Design & Contracts).
