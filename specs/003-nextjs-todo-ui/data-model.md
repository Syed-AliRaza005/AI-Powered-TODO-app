# Data Model: Next.js Todo Web UI

**Feature**: 003-nextjs-todo-ui
**Date**: 2025-12-25
**Phase**: 1 - Data Model Design

## Overview

This document defines the TypeScript data model for the Next.js Todo Web UI, ensuring 100% compatibility with the Phase 1 CLI application (Python). All types are derived from `phase-1/src/models.py` and maintain identical semantics.

## Core Entity: Todo

### TypeScript Interface

```typescript
/**
 * Represents a single todo task.
 *
 * Compatible with Phase 1 CLI Task model (phase-1/src/models.py)
 */
interface Todo {
  /** Unique numeric identifier (auto-assigned by repository) */
  id: number;

  /** Short description of the task (required, non-empty after trimming) */
  title: string;

  /** Detailed information about the task (optional, defaults to empty string) */
  description: string;

  /** Completion status (true = completed, false = incomplete) */
  isCompleted: boolean;

  /** ISO 8601 timestamp when task was created (auto-assigned) */
  createdAt: string;
}
```

### Field Specifications

#### id: number
- **Type**: Positive integer
- **Range**: 1 to Number.MAX_SAFE_INTEGER (9,007,199,254,740,991)
- **Auto-increment**: Assigned by server on creation, never reused
- **Immutable**: Cannot be changed after creation
- **Unique**: Primary identifier, no duplicates allowed
- **Phase 1 mapping**: `Task.id: int`

#### title: string
- **Type**: Non-empty string after trimming whitespace
- **Validation**:
  - MUST NOT be empty string (`""`)
  - MUST NOT be whitespace-only (spaces, tabs, newlines)
  - Automatically trimmed on input (`.trim()`)
  - Minimum length: 1 character (after trim)
  - Maximum length: Unlimited (practical limit ~1000 chars for UI)
- **Required**: Yes (validation error if missing or invalid)
- **Phase 1 mapping**: `Task.title: str` with `repository._validate_title()`
- **Error message**: "Title cannot be empty" or "Task title cannot be empty or whitespace-only"

#### description: string
- **Type**: String (can be empty)
- **Validation**: None (all values accepted including empty string)
- **Required**: No (defaults to empty string `""`)
- **Maximum length**: Unlimited (practical limit ~5000 chars for UI)
- **Phase 1 mapping**: `Task.description: str = ""`

#### isCompleted: boolean
- **Type**: Boolean (true or false only)
- **Default**: `false` (new tasks are incomplete)
- **Mutable**: Can be toggled via Server Action
- **Phase 1 mapping**: `Task.is_completed: bool = False`
- **Note**: Snake_case in Python, camelCase in TypeScript (JavaScript convention)

#### createdAt: string
- **Type**: ISO 8601 date-time string with microseconds
- **Format**: `"YYYY-MM-DDTHH:mm:ss.ffffff"` (e.g., `"2025-12-25T14:30:45.123456"`)
- **Timezone**: Local time (no timezone offset in Phase 1 CLI)
- **Auto-assigned**: Generated on server during creation
- **Immutable**: Cannot be changed after creation
- **Phase 1 mapping**: `Task.created_at: datetime` serialized with `.isoformat()`
- **Display**: Parse with `new Date(createdAt)` and format for human readability

### Derived Properties (UI Only)

These properties are computed in the UI components and not stored in the data model:

```typescript
/**
 * UI helper properties (not in stored data)
 */
type TodoViewModel = Todo & {
  /** Visual status indicator for display: "[X]" or "[ ]" */
  statusIndicator: "[X]" | "[ ]";

  /** Human-readable creation time: "2 hours ago", "Yesterday", etc. */
  createdAtRelative: string;

  /** Formatted creation date: "Dec 25, 2025 at 2:30 PM" */
  createdAtFormatted: string;
};
```

## Form Data Types

### TodoFormData (Create/Edit)

```typescript
/**
 * Form data for creating or editing a todo task.
 * Used with Server Actions and Zod validation.
 */
interface TodoFormData {
  /** Task title (required, will be validated and trimmed) */
  title: string;

  /** Task description (optional, defaults to empty string) */
  description?: string;
}
```

### TodoUpdateData

```typescript
/**
 * Partial update data for editing an existing todo.
 * Only provided fields will be updated.
 */
interface TodoUpdateData {
  /** New title (optional, if provided must be valid) */
  title?: string;

  /** New description (optional, empty string to clear) */
  description?: string;
}
```

## Validation Schemas (Zod)

### todoSchema (Create)

```typescript
import { z } from 'zod';

/**
 * Zod schema for creating a new todo task.
 * Mirrors validation from phase-1/src/repository.py:_validate_title()
 */
export const todoSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(
      val => val.length > 0,
      { message: "Task title cannot be empty or whitespace-only" }
    ),

  description: z.string()
    .optional()
    .default("")
    .transform(val => val || "") // Convert undefined/null to empty string
});

// Inferred TypeScript type from schema
export type TodoInput = z.infer<typeof todoSchema>;
```

### todoUpdateSchema (Edit)

```typescript
/**
 * Zod schema for updating an existing todo task.
 * Both fields optional, but if title provided it must be valid.
 */
export const todoUpdateSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(
      val => val.length > 0,
      { message: "Task title cannot be empty or whitespace-only" }
    )
    .optional(),

  description: z.string()
    .optional()
    .transform(val => val ?? "") // Convert undefined/null to empty string
});

// Inferred TypeScript type from schema
export type TodoUpdateInput = z.infer<typeof todoUpdateSchema>;
```

## Storage Format (JSON)

### File Structure

The data is persisted to `~/.todo-cli/tasks.json` with the following structure (compatible with Phase 1 CLI):

```typescript
/**
 * JSON file structure for ~/.todo-cli/tasks.json
 * Compatible with phase-1/src/repository.py:_save_to_file()
 */
interface TodoStorage {
  /** Next available ID for new tasks */
  next_id: number;

  /** Array of all tasks */
  tasks: Array<{
    id: number;
    title: string;
    description: string;
    is_completed: boolean;  // Note: snake_case in JSON for Python compatibility
    created_at: string;     // Note: snake_case in JSON
  }>;
}
```

### Example JSON

```json
{
  "next_id": 5,
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "is_completed": false,
      "created_at": "2025-12-25T10:30:00.123456"
    },
    {
      "id": 2,
      "title": "Finish hackathon",
      "description": "",
      "is_completed": true,
      "created_at": "2025-12-24T14:20:15.789012"
    }
  ]
}
```

### Serialization/Deserialization

```typescript
/**
 * Convert from JSON storage format (snake_case) to TypeScript interface (camelCase)
 */
function deserializeTodo(json: TodoStorage['tasks'][0]): Todo {
  return {
    id: json.id,
    title: json.title,
    description: json.description,
    isCompleted: json.is_completed,
    createdAt: json.created_at
  };
}

/**
 * Convert from TypeScript interface (camelCase) to JSON storage format (snake_case)
 */
function serializeTodo(todo: Todo): TodoStorage['tasks'][0] {
  return {
    id: todo.id,
    title: todo.title,
    description: todo.description,
    is_completed: todo.isCompleted,
    created_at: todo.createdAt
  };
}
```

## State Transitions

### Task Lifecycle

```
[CREATE] → Incomplete → [TOGGLE] → Completed → [TOGGLE] → Incomplete (loop)
             ↓                         ↓
          [EDIT]                    [EDIT]
             ↓                         ↓
          [DELETE] ← ← ← ← ← ← ← ← [DELETE]
```

### Valid State Transitions

| Current State | Action | New State | Notes |
|--------------|--------|-----------|-------|
| N/A | CREATE | Incomplete | New task with `isCompleted: false` |
| Incomplete | TOGGLE | Completed | Set `isCompleted: true` |
| Completed | TOGGLE | Incomplete | Set `isCompleted: false` |
| Incomplete | EDIT | Incomplete | Update title/description, status unchanged |
| Completed | EDIT | Completed | Update title/description, status unchanged |
| Incomplete | DELETE | N/A (removed) | Permanent removal |
| Completed | DELETE | N/A (removed) | Permanent removal |

### Invalid Transitions (Prevented by UI/Validation)

- Create with empty title → Validation error, no task created
- Edit to empty title → Validation error, no changes saved
- Toggle non-existent task → Error, show toast message
- Delete non-existent task → Error, show toast message

## Error Types

### Validation Errors (Client-Side)

```typescript
/**
 * Validation error from Zod schema
 */
interface ValidationError {
  field: 'title' | 'description';
  message: string;
}

// Examples:
// { field: 'title', message: 'Title cannot be empty' }
// { field: 'title', message: 'Task title cannot be empty or whitespace-only' }
```

### Server Action Errors

```typescript
/**
 * Error types from Server Actions
 */
type ServerActionError =
  | { type: 'TaskNotFoundError'; taskId: number; message: string }
  | { type: 'ValidationError'; field: string; message: string }
  | { type: 'StorageError'; message: string }
  | { type: 'UnknownError'; message: string };

// Examples:
// { type: 'TaskNotFoundError', taskId: 5, message: 'Task with ID 5 not found' }
// { type: 'StorageError', message: 'Could not save to file: Permission denied' }
```

## Relationships

### No Complex Relationships

This is a simple flat data model with no relationships between entities:
- No task categories or tags
- No task hierarchy (parent/child tasks)
- No user associations (single-user application)
- No task assignments or sharing

Future enhancements could add:
- Categories (one-to-many: Category → Tasks)
- Tags (many-to-many: Tasks ↔ Tags)
- Users (one-to-many: User → Tasks)

## Constraints

### Business Rules

1. **Title uniqueness**: Not enforced (users can create duplicate titles)
2. **ID uniqueness**: Enforced (auto-increment, never reused)
3. **ID immutability**: Enforced (cannot change after creation)
4. **createdAt immutability**: Enforced (cannot change after creation)
5. **Description optionality**: Enforced (defaults to empty string)
6. **Title non-empty**: Enforced (validation before save)

### Technical Constraints

1. **ID range**: 1 to 9,007,199,254,740,991 (JavaScript Number.MAX_SAFE_INTEGER)
2. **String encoding**: UTF-8 (supports international characters)
3. **Date format**: ISO 8601 with microseconds
4. **File format**: JSON with 2-space indentation
5. **Atomic writes**: Temp file + rename to prevent corruption

## Data Model Versioning

**Current Version**: 1.0 (matches Phase 1 CLI)

**Compatibility Promise**:
- This data model MUST maintain 100% compatibility with Phase 1 CLI
- Any changes to field names, types, or semantics require a new major version
- JSON file format MUST remain readable by both Phase 1 CLI and Phase 2 Web UI

**Migration Strategy** (if needed in future):
- Version field in JSON: `{ "version": 1, "next_id": 5, "tasks": [...] }`
- Backward-compatible reads (old format still works)
- Forward-compatible writes (new CLI can read old format)
