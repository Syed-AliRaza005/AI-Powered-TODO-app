# Repository API Contract: In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Date**: 2025-12-24
**Contract Type**: Internal API Specification

## Overview

This document defines the API contract for the `TaskRepository` class. This contract serves as the interface between the CLI layer and the data/business logic layer.

## Class: TaskRepository

### Responsibility

The `TaskRepository` is responsible for:
- Managing in-memory storage of tasks
- Enforcing business rules and validation
- Providing CRUD operations with proper error handling
- Managing task ID auto-increment
- Maintaining data integrity

### Storage Contract

**Internal State** (private):
```python
class TaskRepository:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
```

**Guarantees**:
- Tasks are stored in a dictionary keyed by ID for O(1) access
- IDs are auto-incremented starting from 1
- IDs are never reused (even after deletion)
- Dictionary ensures ID uniqueness

## API Methods

### 1. add() - Create Task

**Signature**:
```python
def add(self, title: str, description: str = "") -> Task:
    """
    Create a new task with auto-assigned ID.

    Args:
        title: Task title (required, non-empty)
        description: Task description (optional, defaults to empty string)

    Returns:
        Task: The newly created task with assigned ID

    Raises:
        ValidationError: If title is empty or whitespace-only
    """
```

**Preconditions**:
- `title` is a string
- `description` is a string (can be empty)

**Postconditions**:
- Task created with unique auto-incremented ID
- Task stored in repository
- Task returned to caller
- `_next_id` incremented by 1

**Error Conditions**:
- `ValidationError`: Title is empty (`""`) or whitespace-only (`"   "`)

**Example Usage**:
```python
repo = TaskRepository()

# Success case
task1 = repo.add("Buy groceries", "Milk, eggs, bread")
assert task1.id == 1
assert task1.title == "Buy groceries"
assert task1.is_completed == False

# Error case
try:
    repo.add("   ", "description")
except ValidationError as e:
    print(f"Error: {e}")
```

**Time Complexity**: O(1)

---

### 2. get_all() - List All Tasks

**Signature**:
```python
def get_all(self) -> List[Task]:
    """
    Retrieve all tasks sorted by ID (ascending).

    Returns:
        List[Task]: All tasks in ID order (empty list if no tasks)

    Raises:
        None
    """
```

**Preconditions**: None

**Postconditions**:
- Returns list of all tasks
- List is sorted by ID in ascending order
- Empty list if no tasks exist (NOT an error)

**Error Conditions**: None

**Example Usage**:
```python
repo = TaskRepository()

# Empty repository
tasks = repo.get_all()
assert tasks == []

# With tasks
repo.add("Task 1", "")
repo.add("Task 2", "")
tasks = repo.get_all()
assert len(tasks) == 2
assert tasks[0].id == 1
assert tasks[1].id == 2
```

**Time Complexity**: O(n log n) due to sorting (acceptable for 1000 tasks)

---

### 3. get_by_id() - Retrieve Single Task

**Signature**:
```python
def get_by_id(self, task_id: int) -> Task:
    """
    Retrieve a specific task by its ID.

    Args:
        task_id: The unique identifier of the task

    Returns:
        Task: The task with the given ID

    Raises:
        TaskNotFoundError: If no task with the given ID exists
    """
```

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- Returns the task if it exists
- Task state is unchanged

**Error Conditions**:
- `TaskNotFoundError`: No task with `task_id` exists in repository

**Example Usage**:
```python
repo = TaskRepository()
task = repo.add("Test task", "")

# Success case
retrieved = repo.get_by_id(task.id)
assert retrieved.title == "Test task"

# Error case
try:
    repo.get_by_id(999)
except TaskNotFoundError as e:
    print(f"Error: {e}")
```

**Time Complexity**: O(1)

---

### 4. update() - Modify Task

**Signature**:
```python
def update(
    self,
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None
) -> Task:
    """
    Update a task's title and/or description.

    Args:
        task_id: The unique identifier of the task to update
        title: New title (None = keep current value)
        description: New description (None = keep current value)

    Returns:
        Task: The updated task

    Raises:
        TaskNotFoundError: If no task with the given ID exists
        ValidationError: If new title is empty or whitespace-only
    """
```

**Preconditions**:
- `task_id` is an integer
- At least one of `title` or `description` is provided (not both None)

**Postconditions**:
- Task's title and/or description updated
- Other fields unchanged (ID, is_completed, created_at)
- Updated task returned

**Error Conditions**:
- `TaskNotFoundError`: No task with `task_id` exists
- `ValidationError`: New title is empty or whitespace-only

**Business Rules**:
- `None` value means "keep current value"
- Empty string `""` for description is valid (clears description)
- ID cannot be changed (immutable)
- `is_completed` cannot be changed via update (use toggle)
- `created_at` cannot be changed (immutable)

**Example Usage**:
```python
repo = TaskRepository()
task = repo.add("Original title", "Original description")

# Update title only
updated = repo.update(task.id, title="New title")
assert updated.title == "New title"
assert updated.description == "Original description"

# Update description only
updated = repo.update(task.id, description="New description")
assert updated.title == "New title"
assert updated.description == "New description"

# Update both
updated = repo.update(task.id, title="Final title", description="Final desc")
assert updated.title == "Final title"
assert updated.description == "Final desc"

# Error case: empty title
try:
    repo.update(task.id, title="   ")
except ValidationError as e:
    print(f"Error: {e}")
```

**Time Complexity**: O(1)

---

### 5. delete() - Remove Task

**Signature**:
```python
def delete(self, task_id: int) -> None:
    """
    Permanently remove a task from the repository.

    Args:
        task_id: The unique identifier of the task to delete

    Returns:
        None

    Raises:
        TaskNotFoundError: If no task with the given ID exists
    """
```

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- Task removed from repository
- Task ID is NOT reused (counter never decrements)
- Other tasks' IDs remain unchanged

**Error Conditions**:
- `TaskNotFoundError`: No task with `task_id` exists

**Business Rules**:
- Deletion is permanent (no soft delete, no undo)
- Deleted IDs are never reused
- Cannot delete non-existent task (error)

**Example Usage**:
```python
repo = TaskRepository()
task1 = repo.add("Task 1", "")
task2 = repo.add("Task 2", "")
task3 = repo.add("Task 3", "")

# Delete middle task
repo.delete(task2.id)

# Verify deletion
tasks = repo.get_all()
assert len(tasks) == 2
assert tasks[0].id == 1
assert tasks[1].id == 3

# Error case: delete again
try:
    repo.delete(task2.id)
except TaskNotFoundError as e:
    print(f"Error: {e}")

# Next task gets ID 4 (not 2)
task4 = repo.add("Task 4", "")
assert task4.id == 4
```

**Time Complexity**: O(1)

---

### 6. toggle_completion() - Toggle Status

**Signature**:
```python
def toggle_completion(self, task_id: int) -> Task:
    """
    Toggle a task's completion status (True ↔ False).

    Args:
        task_id: The unique identifier of the task

    Returns:
        Task: The task with updated completion status

    Raises:
        TaskNotFoundError: If no task with the given ID exists
    """
```

**Preconditions**:
- `task_id` is an integer

**Postconditions**:
- Task's `is_completed` flipped: `True → False` or `False → True`
- Other fields unchanged
- Updated task returned

**Error Conditions**:
- `TaskNotFoundError`: No task with `task_id` exists

**Business Rules**:
- Simple boolean toggle (no partial states)
- Can toggle multiple times
- Toggle is idempotent in pairs: toggle(toggle(x)) == x

**Example Usage**:
```python
repo = TaskRepository()
task = repo.add("Test task", "")
assert task.is_completed == False

# Mark as complete
updated = repo.toggle_completion(task.id)
assert updated.is_completed == True

# Mark as incomplete again
updated = repo.toggle_completion(task.id)
assert updated.is_completed == False

# Error case
try:
    repo.toggle_completion(999)
except TaskNotFoundError as e:
    print(f"Error: {e}")
```

**Time Complexity**: O(1)

---

## Exception Hierarchy

```python
class TodoError(Exception):
    """Base exception for all todo application errors."""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class TaskNotFoundError(TodoError):
    """Raised when a task ID doesn't exist."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        self.message = f"Task with ID {task_id} not found"
        super().__init__(self.message)
```

**Exception Handling Contract**:
- All exceptions inherit from `TodoError` for easy catching
- All exceptions have meaningful error messages
- CLI layer catches all exceptions and displays user-friendly messages
- Repository never catches its own exceptions (let them propagate)

## Helper Methods (Private)

### _validate_title()

```python
def _validate_title(self, title: str) -> str:
    """
    Validate task title according to business rules.

    Args:
        title: The title to validate

    Returns:
        str: Stripped/cleaned title

    Raises:
        ValidationError: If title is invalid
    """
    if not title or not title.strip():
        raise ValidationError(
            "Task title cannot be empty or whitespace-only"
        )
    return title.strip()
```

**Usage**: Called internally by `add()` and `update()` methods

---

### _task_exists()

```python
def _task_exists(self, task_id: int) -> bool:
    """
    Check if a task with given ID exists.

    Args:
        task_id: The task ID to check

    Returns:
        bool: True if task exists, False otherwise
    """
    return task_id in self._tasks
```

**Usage**: Called internally before operations that require task existence

---

## Invariants

The repository maintains these invariants at all times:

1. **ID Uniqueness**: Each task has a unique ID
2. **ID Positivity**: All IDs are positive integers (>= 1)
3. **ID Monotonicity**: IDs always increase (never reused)
4. **Title Non-Empty**: All stored tasks have non-empty, non-whitespace titles
5. **Type Safety**: All fields match their type annotations

**Testing Invariants**: Each test should verify relevant invariants hold after operations

---

## Performance Contracts

| Method | Time Complexity | Space Complexity | Notes |
|--------|----------------|------------------|-------|
| `add()` | O(1) | O(1) | Dict insert + counter increment |
| `get_all()` | O(n log n) | O(n) | Dict values + sort by ID |
| `get_by_id()` | O(1) | O(1) | Dict lookup |
| `update()` | O(1) | O(1) | Dict lookup + field update |
| `delete()` | O(1) | O(1) | Dict removal |
| `toggle_completion()` | O(1) | O(1) | Dict lookup + boolean flip |

**Total Storage**: O(n) where n = number of tasks

**Scalability**: Tested with 1000 tasks, all operations < 1 second

---

## Thread Safety

**Phase I**: NOT thread-safe (single-user, single-thread assumed)

**Future**: If multi-threading needed, add locks:
```python
from threading import Lock

class TaskRepository:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
        self._lock = Lock()  # For thread safety

    def add(self, title: str, description: str = "") -> Task:
        with self._lock:
            # Implementation
```

---

## State Diagram

```
TaskRepository State Machine

┌──────────────────┐
│ Initial State    │
│ _tasks = {}      │
│ _next_id = 1     │
└────────┬─────────┘
         │
         │ add(title, desc)
         ↓
┌──────────────────┐
│ Task Created     │
│ _tasks[1] = task │
│ _next_id = 2     │
└────────┬─────────┘
         │
         ├─→ get_all() → [task]
         │
         ├─→ get_by_id(1) → task
         │
         ├─→ update(1, ...) → updated task
         │
         ├─→ toggle(1) → task with flipped status
         │
         └─→ delete(1) → (task removed)
                          _next_id still 2
```

---

## Testing Contract

### Unit Test Requirements

Each method requires:

1. **Happy path test**: Normal operation succeeds
2. **Edge case tests**: Boundary conditions handled
3. **Error tests**: All exceptions raised correctly
4. **Invariant tests**: Invariants maintained

### Example Test Structure

```python
class TestTaskRepository:
    def test_add_success(self):
        """Test successful task creation"""
        repo = TaskRepository()
        task = repo.add("Test", "Description")
        assert task.id == 1
        assert task.title == "Test"
        assert task.description == "Description"
        assert task.is_completed == False

    def test_add_empty_title_raises_error(self):
        """Test that empty title raises ValidationError"""
        repo = TaskRepository()
        with pytest.raises(ValidationError):
            repo.add("", "Description")

    def test_add_whitespace_title_raises_error(self):
        """Test that whitespace-only title raises ValidationError"""
        repo = TaskRepository()
        with pytest.raises(ValidationError):
            repo.add("   ", "Description")

    def test_get_by_id_not_found_raises_error(self):
        """Test that non-existent ID raises TaskNotFoundError"""
        repo = TaskRepository()
        with pytest.raises(TaskNotFoundError):
            repo.get_by_id(999)

    # ... more tests
```

---

## Implementation Checklist

- [ ] `TaskRepository` class defined
- [ ] `__init__` initializes storage and counter
- [ ] `add()` method implemented with validation
- [ ] `get_all()` method returns sorted list
- [ ] `get_by_id()` method with error handling
- [ ] `update()` method with partial update support
- [ ] `delete()` method removes task permanently
- [ ] `toggle_completion()` method flips boolean
- [ ] `_validate_title()` helper enforces title rules
- [ ] Custom exceptions defined (ValidationError, TaskNotFoundError)
- [ ] All methods have type hints
- [ ] All methods have docstrings
- [ ] Unit tests for all methods (happy path + errors)
- [ ] Invariants verified in tests
- [ ] Performance tested with 1000 tasks

---

## Integration with CLI Layer

The CLI layer MUST:

1. Import `TaskRepository` and exception types
2. Create single repository instance at startup
3. Call repository methods based on user commands
4. Catch all `TodoError` exceptions
5. Convert exceptions to user-friendly messages
6. Never access `_tasks` or `_next_id` directly (private)

**Example CLI Integration**:
```python
from repository import TaskRepository, ValidationError, TaskNotFoundError

class TodoCLI:
    def __init__(self):
        self.repo = TaskRepository()

    def handle_add_command(self):
        title = input("Enter task title: ")
        description = input("Enter task description: ")

        try:
            task = self.repo.add(title, description)
            console.print(f"[green]✓ Task #{task.id} created[/green]")
        except ValidationError as e:
            console.print(f"[red]✗ Error: {e.message}[/red]")
```

---

## Contract Version

**Version**: 1.0
**Status**: Draft
**Last Updated**: 2025-12-24

This contract is binding between the Repository layer and the CLI layer. Changes to this contract require updating both layers and their tests.
