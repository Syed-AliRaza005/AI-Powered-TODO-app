# CLI Interface Contract: In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Date**: 2025-12-24
**Contract Type**: Command-Line Interface Specification

## Overview

This document defines the command-line interface contract for the Todo CLI application. It specifies all commands, their inputs, outputs, error handling, and user interaction patterns.

## Interface Style

**Type**: Interactive Menu-Driven CLI
**Framework**: Rich library for formatted output
**Input Method**: Prompted input (not command-line arguments)

## Application Lifecycle

### Startup

**Command**: `uv run python main.py` or `uv run main.py`

**Startup Sequence**:
1. Display application banner/title
2. Load in-memory storage (empty on first run)
3. Display main menu
4. Enter command loop

**Expected Output**:
```
╔═══════════════════════════════════════╗
║     📝 Todo CLI Application v1.0      ║
║   Manage your tasks with ease!        ║
╚═══════════════════════════════════════╝

Available commands: add, list, update, delete, done, help, exit
```

**Startup Time**: < 2 seconds (Success Criteria SC-005)

### Main Loop

**Pattern**: REPL (Read-Eval-Print Loop)

```
1. Display prompt: "Enter command: "
2. Read user input
3. Parse command
4. Execute operation
5. Display result
6. Repeat until 'exit' command
```

**Error Recovery**: Invalid commands return to prompt (no crash)

### Shutdown

**Command**: `exit`

**Shutdown Sequence**:
1. Display goodbye message
2. Exit gracefully (exit code 0)
3. Data is lost (in-memory only, expected behavior)

**Expected Output**:
```
Goodbye! Your tasks will be lost (in-memory only).
Run again to start fresh.
```

## Command Specifications

### 1. ADD - Create New Task

**Command**: `add`

**Purpose**: Create a new task with title and description

**Input Flow**:
```
Enter command: add
Enter task title: [user input]
Enter task description (optional, press Enter to skip): [user input]
```

**Validation**:
- Title MUST NOT be empty
- Title MUST NOT be whitespace-only
- Description is optional (empty string accepted)

**Success Response**:
```
✓ Task #1 created successfully: Buy groceries
```

**Error Responses**:
```
✗ Error: Task title cannot be empty or whitespace-only
Please try again.
```

**Performance**: < 1 second (SC-001)

**Example Session**:
```
Enter command: add
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
✓ Task #1 created successfully: Buy groceries
```

### 2. LIST - Display All Tasks

**Command**: `list`

**Purpose**: Display all tasks in formatted table

**Input**: No additional input required

**Success Response** (with tasks):
```
┌────────┬────┬─────────────────────┬───────────────────────────┐
│ Status │ ID │ Title               │ Description               │
├────────┼────┼─────────────────────┼───────────────────────────┤
│ [ ]    │  1 │ Buy groceries       │ Milk, eggs, bread         │
│ [X]    │  2 │ Finish report       │ Q4 financial summary      │
│ [ ]    │  3 │ Call dentist        │ Schedule cleaning         │
└────────┴────┴─────────────────────┴───────────────────────────┘

Total: 3 tasks (1 completed, 2 incomplete)
```

**Empty State Response**:
```
No tasks found. Create your first task to get started!
Use the 'add' command to create a task.
```

**Display Rules**:
- Tasks sorted by ID (ascending)
- Status: `[ ]` for incomplete, `[X]` for complete
- Color: Green for completed rows, default for incomplete
- Title truncated at 50 chars with `...` if longer
- Description truncated at 60 chars with `...` if longer

**Performance**: < 1 second (SC-002)

### 3. UPDATE - Modify Task

**Command**: `update`

**Purpose**: Update title and/or description of existing task

**Input Flow**:
```
Enter command: update
Enter task ID: [user input]
Enter new title (press Enter to keep current): [user input]
Enter new description (press Enter to keep current): [user input]
```

**Validation**:
- ID MUST be numeric
- ID MUST exist in system
- If title provided, MUST NOT be empty/whitespace-only
- Empty input (Enter) keeps current value

**Success Response**:
```
✓ Task #2 updated successfully

Updated task:
[ ] #2: Buy organic groceries - Milk, eggs, bread, vegetables
```

**Error Responses**:
```
✗ Error: Invalid ID format. Please provide a numeric ID (e.g., 1, 2, 3)

✗ Error: Task with ID 99 not found

✗ Error: Task title cannot be empty or whitespace-only
```

**Performance**: < 1 second (SC-003)

**Example Session**:
```
Enter command: update
Enter task ID: 1
Enter new title (press Enter to keep current): Buy organic groceries
Enter new description (press Enter to keep current): [Enter]
✓ Task #1 updated successfully
```

### 4. DELETE - Remove Task

**Command**: `delete`

**Purpose**: Permanently remove a task from the system

**Input Flow**:
```
Enter command: delete
Enter task ID: [user input]
Confirm deletion of task #[id]: "[title]"? (yes/no): [user input]
```

**Validation**:
- ID MUST be numeric
- ID MUST exist in system
- Confirmation MUST be "yes" (case-insensitive) to proceed

**Success Response**:
```
✓ Task #3 deleted successfully
```

**Cancelled Response**:
```
Deletion cancelled.
```

**Error Responses**:
```
✗ Error: Invalid ID format. Please provide a numeric ID

✗ Error: Task with ID 99 not found
```

**Performance**: < 1 second (SC-003)

**Example Session**:
```
Enter command: delete
Enter task ID: 3
Confirm deletion of task #3: "Call dentist"? (yes/no): yes
✓ Task #3 deleted successfully
```

### 5. DONE - Toggle Completion Status

**Command**: `done`

**Purpose**: Toggle task between completed and incomplete

**Input Flow**:
```
Enter command: done
Enter task ID: [user input]
```

**Validation**:
- ID MUST be numeric
- ID MUST exist in system

**Success Response** (marking complete):
```
✓ Task #1 marked as completed
[X] #1: Buy groceries
```

**Success Response** (marking incomplete):
```
✓ Task #1 marked as incomplete
[ ] #1: Buy groceries
```

**Error Responses**:
```
✗ Error: Invalid ID format. Please provide a numeric ID

✗ Error: Task with ID 99 not found
```

**Performance**: < 1 second (SC-003)

**Example Session**:
```
Enter command: done
Enter task ID: 1
✓ Task #1 marked as completed
```

### 6. HELP - Display Help Information

**Command**: `help`

**Purpose**: Show available commands with usage examples

**Input**: No additional input required

**Output**:
```
╔═══════════════════════════════════════════════════════════════╗
║                    Todo CLI - Help                            ║
╚═══════════════════════════════════════════════════════════════╝

Available Commands:

  add       Create a new task
            Example: add → prompts for title and description

  list      Display all tasks in a table
            Example: list → shows all tasks with status

  update    Modify an existing task's title or description
            Example: update → prompts for task ID and new values

  delete    Remove a task permanently
            Example: delete → prompts for task ID and confirmation

  done      Toggle task completion status
            Example: done → prompts for task ID

  help      Show this help message
            Example: help → displays this information

  exit      Close the application (data will be lost)
            Example: exit → quits the program

Status Indicators:
  [ ]  Incomplete task
  [X]  Completed task

Note: This is an in-memory application. All data is lost when you exit.
```

### 7. EXIT - Close Application

**Command**: `exit`

**Purpose**: Gracefully shutdown the application

**Input**: No additional input required

**Output**:
```
╔═══════════════════════════════════════════════════════════════╗
║                       Goodbye!                                ║
╚═══════════════════════════════════════════════════════════════╝

Your tasks will be lost (in-memory only).
Run the application again to start fresh.

Have a productive day! 📝
```

**Exit Code**: 0 (success)

## Error Handling

### Invalid Command

**Input**: Any unrecognized command

**Response**:
```
✗ Unknown command: 'xyz'
Type 'help' to see available commands.
```

### Keyboard Interrupt (Ctrl+C)

**Behavior**: Graceful shutdown

**Response**:
```

╔═══════════════════════════════════════════════════════════════╗
║              Application interrupted by user                  ║
╚═══════════════════════════════════════════════════════════════╝

Goodbye! Your tasks will be lost.
```

**Exit Code**: 0 (not an error, user-initiated)

### Unexpected Error

**Behavior**: Catch all exceptions, display user-friendly message, log error (if logging implemented)

**Response**:
```
✗ An unexpected error occurred. Please try again.
If the problem persists, please report this issue.

Error details: [error type and message]
```

**Exit Code**: Continue running (return to prompt)

## Input Validation Rules

### Numeric ID Input

**Valid**:
- `1`, `2`, `100`, `999`
- Leading zeros removed: `007` → `7`
- Positive integers only

**Invalid**:
- Empty input: `""`
- Non-numeric: `"abc"`, `"1a"`, `"#1"`
- Negative: `-1`
- Zero: `0`
- Floats: `1.5`

**Validation Function**:
```python
def validate_id_input(input_str: str) -> int:
    """
    Validate and parse task ID from user input.

    Raises:
        InvalidInputError: If input is not a valid positive integer
    """
    if not input_str.strip():
        raise InvalidInputError("ID cannot be empty")

    try:
        task_id = int(input_str)
        if task_id <= 0:
            raise InvalidInputError("ID must be a positive number")
        return task_id
    except ValueError:
        raise InvalidInputError(
            f"Invalid ID format: '{input_str}'. Please provide a numeric ID"
        )
```

### Title Input

**Valid**:
- Any non-empty string with at least one non-whitespace character
- "Buy groceries" ✓
- "  Task with spaces  " ✓ (trimmed to "Task with spaces")
- "📝 Email client" ✓ (Unicode supported)

**Invalid**:
- Empty string: `""`
- Whitespace only: `"   "`, `"\t"`, `"\n"`

**Validation Function**:
```python
def validate_title(title: str) -> str:
    """
    Validate task title.

    Raises:
        ValidationError: If title is empty or whitespace-only
    """
    if not title or not title.strip():
        raise ValidationError("Task title cannot be empty or whitespace-only")
    return title.strip()
```

### Description Input

**Valid**: Any string (including empty)
- `""` ✓
- `"Some description"` ✓
- `"   "` ✓ (whitespace is allowed for description)

**No Validation Required**: Description is optional and accepts any value

## Display Formatting

### Rich Library Components

**Tables**: `rich.table.Table`
- Grid style: rounded corners
- Header style: bold cyan
- Border: Single line

**Console**: `rich.console.Console`
- Color support: auto-detect
- Markup: enabled for color codes

**Status Messages**:
- Success: `[green]✓[/green]` prefix
- Error: `[red]✗[/red]` prefix
- Info: `[cyan]ℹ[/cyan]` prefix

**Color Scheme**:
- Success messages: Green
- Error messages: Red
- Info messages: Cyan
- Completed tasks: Green
- Incomplete tasks: Default (white/terminal default)
- Headers: Bold Cyan

### Text Truncation

**Title Column**: Max 50 characters
```python
title_display = title if len(title) <= 50 else title[:47] + "..."
```

**Description Column**: Max 60 characters
```python
desc_display = desc if len(desc) <= 60 else desc[:57] + "..."
```

## Performance Contracts

| Operation | Max Response Time | Metric | Success Criteria |
|-----------|-------------------|--------|------------------|
| Startup | 2 seconds | Time to first prompt | SC-005 |
| add | 1 second | Create + confirm | SC-001 |
| list | 1 second | Display table | SC-002 |
| update | 1 second | Update + confirm | SC-003 |
| delete | 1 second | Delete + confirm | SC-003 |
| done | 1 second | Toggle + confirm | SC-003 |
| help | 1 second | Display help | (implied) |
| exit | 1 second | Shutdown | (implied) |

**Load Testing**: All operations maintain performance with 1000 tasks (SC-006)

## Accessibility Considerations

**Color Blindness**: Status symbols (`[ ]`, `[X]`) work without color
**Screen Readers**: Plain text output mode (fallback if Rich not available)
**Terminal Compatibility**: Graceful degradation on basic terminals

## Example Complete Session

```
╔═══════════════════════════════════════╗
║     📝 Todo CLI Application v1.0      ║
║   Manage your tasks with ease!        ║
╚═══════════════════════════════════════╝

Available commands: add, list, update, delete, done, help, exit

Enter command: add
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
✓ Task #1 created successfully: Buy groceries

Enter command: add
Enter task title: Finish report
Enter task description (optional): Q4 financial summary
✓ Task #2 created successfully: Finish report

Enter command: list
┌────────┬────┬─────────────────────┬───────────────────────────┐
│ Status │ ID │ Title               │ Description               │
├────────┼────┼─────────────────────┼───────────────────────────┤
│ [ ]    │  1 │ Buy groceries       │ Milk, eggs, bread         │
│ [ ]    │  2 │ Finish report       │ Q4 financial summary      │
└────────┴────┴─────────────────────┴───────────────────────────┘

Total: 2 tasks (0 completed, 2 incomplete)

Enter command: done
Enter task ID: 1
✓ Task #1 marked as completed

Enter command: list
┌────────┬────┬─────────────────────┬───────────────────────────┐
│ Status │ ID │ Title               │ Description               │
├────────┼────┼─────────────────────┼───────────────────────────┤
│ [X]    │  1 │ Buy groceries       │ Milk, eggs, bread         │
│ [ ]    │  2 │ Finish report       │ Q4 financial summary      │
└────────┴────┴─────────────────────┴───────────────────────────┘

Total: 2 tasks (1 completed, 1 incomplete)

Enter command: exit
╔═══════════════════════════════════════════════════════════════╗
║                       Goodbye!                                ║
╚═══════════════════════════════════════════════════════════════╝

Your tasks will be lost (in-memory only).
Run the application again to start fresh.

Have a productive day! 📝
```

## Implementation Checklist

- [ ] Interactive command loop implemented
- [ ] All 7 commands (add, list, update, delete, done, help, exit) functional
- [ ] Input validation for IDs and titles
- [ ] Rich table formatting for task display
- [ ] Color coding for completion status
- [ ] Error messages user-friendly and actionable
- [ ] Confirmation prompts for destructive operations (delete)
- [ ] Help command provides clear examples
- [ ] Graceful handling of Ctrl+C
- [ ] Performance targets met (< 1 second operations)
- [ ] Startup time < 2 seconds
- [ ] All error scenarios tested (FR-011, FR-012)

## Testing Contract

### Manual Test Cases

1. **Happy Path**: Create → List → Update → Done → List → Delete → List
2. **Empty Title**: Try to create task with empty title
3. **Invalid ID**: Try to update/delete/done with non-numeric ID
4. **Non-existent ID**: Try to update/delete/done with ID 999
5. **Empty List**: Run list command with no tasks
6. **Confirmation Cancel**: Start delete, then type "no"
7. **Help Display**: Run help command
8. **Graceful Exit**: Run exit command
9. **Interrupt**: Press Ctrl+C during operation

### Automated Integration Tests

```python
def test_cli_add_command():
    """Test add command creates task successfully"""

def test_cli_list_command():
    """Test list command displays all tasks"""

def test_cli_update_command():
    """Test update command modifies task"""

def test_cli_delete_command():
    """Test delete command removes task"""

def test_cli_done_command():
    """Test done command toggles status"""

def test_cli_invalid_command():
    """Test unknown command shows error"""

def test_cli_invalid_id():
    """Test non-numeric ID shows validation error"""

def test_cli_empty_title():
    """Test empty title shows validation error"""
```

## Contract Version

**Version**: 1.0
**Status**: Draft
**Last Updated**: 2025-12-24

This contract serves as the agreement between the CLI layer and the Repository layer. The CLI is responsible for user interaction and display; the Repository is responsible for business logic and data management.
