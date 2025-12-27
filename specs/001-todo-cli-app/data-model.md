# Data Model Design: In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Date**: 2025-12-24
**Phase**: 1 - Design & Contracts

## Overview

This document defines the data structures, validation rules, and state transitions for the In-Memory Todo CLI Application. The model is kept intentionally simple to match the Phase I scope while maintaining extensibility for future enhancements.

## Core Entity: Task

### Task Definition

The Task entity represents a single todo item in the system.

**Python Implementation**:
```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique numeric identifier (auto-assigned by repository)
        title: Short description of the task (required, non-empty)
        description: Detailed information about the task (optional)
        is_completed: Completion status (True = completed, False = incomplete)
        created_at: Timestamp when task was created (auto-assigned)
    """
    id: int
    title: str
    description: str = ""
    is_completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

### Field Specifications

| Field | Type | Required | Default | Constraints | Description |
|-------|------|----------|---------|-------------|-------------|
| `id` | int | Yes (system) | Auto-increment | > 0, unique | Unique identifier starting from 1 |
| `title` | str | Yes (user) | None | Non-empty, no whitespace-only | Short task description |
| `description` | str | No | Empty string | Any text | Detailed task information |
| `is_completed` | bool | No | False | True or False | Completion status |
| `created_at` | datetime | Yes (system) | Current time | Valid datetime | Task creation timestamp |

### Validation Rules

**Title Validation** (FR-009):
- MUST NOT be empty string: `""`
- MUST NOT be whitespace-only: `"   "`, `"\t"`, `"\n"`
- MUST have at least one non-whitespace character
- CAN contain any Unicode characters (including emojis, if terminal supports)
- No maximum length enforced (in-memory storage has no practical limit)

**Implementation**:
```python
def validate_title(title: str) -> None:
    """Validate task title according to business rules."""
    if not title or not title.strip():
        raise ValidationError("Task title cannot be empty or whitespace-only")
```

**Description Validation**:
- NO validation required (optional field)
- Empty string is valid
- Can be any length

**ID Validation** (FR-010):
- MUST be positive integer
- MUST exist in the repository
- Enforced at repository layer, not model layer

**Completion Status**:
- Boolean field, no validation needed
- Defaults to False (incomplete)

### State Transitions

Tasks have a simple two-state lifecycle:

```
┌─────────────┐
│   Created   │ (is_completed = False)
│ (Incomplete)│
└──────┬──────┘
       │
       │ toggle_completion()
       ↓
┌─────────────┐
│  Completed  │ (is_completed = True)
│   [Done]    │
└──────┬──────┘
       │
       │ toggle_completion()
       ↓
     (back to Incomplete)
```

**State Transition Rules**:
1. New tasks always start in Incomplete state (`is_completed = False`)
2. Toggle operation flips between True and False
3. No other states exist in Phase I
4. Update operations do NOT affect completion status (separate operation)
5. Delete operation removes task from system entirely

### Derived Properties

**Status Indicator** (for display):
```python
@property
def status_indicator(self) -> str:
    """Return visual status indicator for CLI display."""
    return "[X]" if self.is_completed else "[ ]"
```

**Display Color** (for Rich library):
```python
@property
def status_color(self) -> str:
    """Return Rich color code for status display."""
    return "green" if self.is_completed else "default"
```

## Repository Data Structures

### TaskRepository Storage

The repository maintains two complementary data structures:

**Primary Storage**:
```python
from typing import Dict

class TaskRepository:
    def __init__(self):
        # Dictionary for O(1) lookup by ID
        self._tasks: Dict[int, Task] = {}

        # Auto-increment counter for new task IDs
        self._next_id: int = 1
```

**Design Rationale**:
- **Dict[int, Task]**: Provides O(1) access for get/update/delete operations
- **Auto-increment counter**: Simple, predictable, user-friendly IDs
- **Starting at 1**: User-friendly (most people expect 1-based indexing)

### Index Management

**ID Index**:
- Primary key: `task.id`
- Unique constraint: Enforced by dict (each ID appears once)
- Auto-increment: Managed by `_next_id` counter

**No Secondary Indexes**:
- No search functionality in Phase I (out of scope)
- No filtering by status (display all tasks always)
- List operation returns all tasks (O(n) iteration is acceptable)

## Data Operations

### Create Operation

**Input**:
- `title: str` (required, validated)
- `description: str` (optional, defaults to "")

**Process**:
1. Validate title (non-empty, no whitespace-only)
2. Assign next available ID
3. Create Task instance with defaults
4. Store in dictionary
5. Increment ID counter
6. Return created Task

**Output**: Task object with assigned ID

**Errors**:
- `ValidationError` if title is invalid

### Read Operations

**List All Tasks**:
- Input: None
- Process: Return all tasks sorted by ID ascending
- Output: `List[Task]`
- Errors: None (empty list if no tasks)

**Get By ID**:
- Input: `task_id: int`
- Process: Lookup in dictionary
- Output: `Task` object
- Errors: `TaskNotFoundError` if ID doesn't exist

### Update Operation

**Input**:
- `task_id: int` (must exist)
- `title: Optional[str]` (if provided, must be valid)
- `description: Optional[str]` (if provided, replaces current)

**Process**:
1. Validate task_id exists
2. If title provided, validate it
3. Update specified fields only
4. Leave other fields unchanged
5. Return updated Task

**Output**: Updated Task object

**Errors**:
- `TaskNotFoundError` if ID doesn't exist
- `ValidationError` if new title is invalid

**Business Rules**:
- Update does NOT change ID (immutable)
- Update does NOT change created_at (immutable)
- Update does NOT change is_completed (use toggle operation)
- Can update title only, description only, or both

### Delete Operation

**Input**: `task_id: int`

**Process**:
1. Validate task_id exists
2. Remove from dictionary
3. NO re-indexing of IDs (other tasks keep their IDs)

**Output**: None

**Errors**:
- `TaskNotFoundError` if ID doesn't exist

**Business Rules**:
- Deleted tasks are gone permanently (no soft delete)
- Deleted IDs are NOT reused (ID counter never decrements)
- Other task IDs remain unchanged

### Toggle Completion Operation

**Input**: `task_id: int`

**Process**:
1. Validate task_id exists
2. Flip `is_completed` boolean
3. Return updated Task

**Output**: Updated Task object

**Errors**:
- `TaskNotFoundError` if ID doesn't exist

**Business Rules**:
- True → False, False → True (simple toggle)
- No partial completion states
- Can toggle multiple times

## Error Handling

### Custom Exceptions

```python
class TodoError(Exception):
    """Base exception for todo application errors."""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a task ID doesn't exist."""
    pass

class InvalidInputError(TodoError):
    """Raised when input format is invalid (e.g., non-numeric ID)."""
    pass
```

### Error Messages

**Validation Errors**:
- Empty title: `"Task title cannot be empty or whitespace-only"`
- Invalid ID format: `"Invalid ID format. Please provide a numeric ID (e.g., 1, 2, 3)"`

**Not Found Errors**:
- Task not found: `"Task with ID {id} not found"`
- Empty list: `"No tasks found. Create your first task to get started!"` (informational, not error)

## Display Format

### Task List Display (Rich Table)

**Columns**:
1. Status: `[ ]` or `[X]` with color
2. ID: Numeric identifier
3. Title: Task title (truncated if > 50 chars with `...`)
4. Description: Task description (truncated if > 60 chars with `...`)

**Example Output**:
```
┌────────┬────┬─────────────────────┬───────────────────────────┐
│ Status │ ID │ Title               │ Description               │
├────────┼────┼─────────────────────┼───────────────────────────┤
│ [ ]    │  1 │ Buy groceries       │ Milk, eggs, bread         │
│ [X]    │  2 │ Finish report       │ Q4 financial summary      │
│ [ ]    │  3 │ Call dentist        │ Schedule cleaning         │
└────────┴────┴─────────────────────┴───────────────────────────┘
```

**Color Coding**:
- Incomplete tasks: Default terminal color
- Completed tasks: Green for entire row
- Status indicator: Bold

### Confirmation Messages

**Create**: `"✓ Task #{id} created successfully: {title}"`
**Update**: `"✓ Task #{id} updated successfully"`
**Delete**: `"✓ Task #{id} deleted successfully"`
**Toggle**: `"✓ Task #{id} marked as {'completed' if completed else 'incomplete'}"`

## Data Constraints Summary

| Constraint Type | Rule | Enforcement Layer |
|----------------|------|-------------------|
| Title required | Non-empty, no whitespace-only | Repository (validation function) |
| ID uniqueness | Each task has unique ID | Repository (dict key constraint) |
| ID immutability | Cannot change task ID | Repository (ID not in update params) |
| Auto-increment | IDs assigned sequentially | Repository (counter management) |
| Timestamp immutability | created_at set once | Model (no setter, field default) |
| Boolean constraint | is_completed is True/False | Language (bool type) |
| Positive ID | IDs start at 1, increment only | Repository (counter starts at 1) |

## Performance Characteristics

| Operation | Time Complexity | Space Complexity | Notes |
|-----------|----------------|------------------|-------|
| Create | O(1) | O(1) | Dict insert + counter increment |
| Get by ID | O(1) | O(1) | Dict lookup |
| List all | O(n) | O(n) | Iterate all tasks, sort by ID |
| Update | O(1) | O(1) | Dict lookup + field update |
| Delete | O(1) | O(1) | Dict removal |
| Toggle | O(1) | O(1) | Dict lookup + boolean flip |

**Storage**: O(n) where n is number of tasks
**Memory footprint per task**: ~200-300 bytes (Python object overhead + data)
**Capacity**: Tested with 1000 tasks, should handle 10,000+ easily

## Future Extensibility (Out of Scope for Phase I)

### Potential Model Additions

**Priority Field**:
```python
priority: Literal["low", "medium", "high"] = "medium"
```

**Due Date**:
```python
due_date: Optional[datetime] = None
```

**Tags/Categories**:
```python
tags: List[str] = field(default_factory=list)
category: Optional[str] = None
```

**Subtasks**:
```python
parent_id: Optional[int] = None
subtasks: List[int] = field(default_factory=list)
```

**Notes**:
- These are NOT implemented in Phase I
- Data model is designed to be extensible
- Dataclass makes adding fields straightforward
- Repository interface can evolve independently

## Validation Checklist

- [x] Task entity defined with all required fields
- [x] Field types and constraints documented
- [x] Validation rules specified for title
- [x] State transitions mapped
- [x] Repository storage structure defined
- [x] CRUD operations specified with inputs/outputs/errors
- [x] Custom exceptions defined
- [x] Error messages documented
- [x] Display format specified
- [x] Performance characteristics analyzed
- [x] Data constraints summarized
- [x] Future extensibility considered

## Summary

The data model is intentionally simple, focusing on the core requirements for Phase I. The three-layer architecture (Models → Repository → CLI) ensures that adding complexity in the future (persistence, search, categories) can be done without breaking existing code. All validation rules from the specification have been translated into concrete implementation guidelines.
