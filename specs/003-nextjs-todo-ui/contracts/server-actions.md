# Server Actions Contract: Next.js Todo Web UI

**Feature**: 003-nextjs-todo-ui
**Date**: 2025-12-25
**Phase**: 1 - API Contracts

## Overview

This document defines the contract for all Server Actions in the Next.js Todo Web UI. Server Actions replace traditional REST APIs and are called directly from Client Components or forms. All actions are colocated in `app/actions/todos.ts`.

## Architecture

**Pattern**: Next.js 14 Server Actions
**Location**: `phase-2/app/actions/todos.ts`
**Usage**: Called from Client Components (TodoItem, AddTodoForm) and Server Components (page.tsx)

**Key Characteristics**:
- Run on Node.js server with filesystem access
- Can be called directly from client without fetch()
- Support progressive enhancement (work without JavaScript)
- Use 'use server' directive
- Return serializable data only (no functions, class instances)

## Common Types

```typescript
/**
 * Success response wrapper
 */
type ActionSuccess<T> = {
  success: true;
  data: T;
};

/**
 * Error response wrapper
 */
type ActionError = {
  success: false;
  error: {
    type: 'TaskNotFoundError' | 'ValidationError' | 'StorageError' | 'UnknownError';
    message: string;
    field?: string; // For validation errors
    taskId?: number; // For TaskNotFoundError
  };
};

/**
 * Standard action result type
 */
type ActionResult<T> = ActionSuccess<T> | ActionError;
```

## Server Actions

### 1. getTodos

**Purpose**: Retrieve all todo tasks sorted by ID

**Signature**:
```typescript
async function getTodos(): Promise<ActionResult<Todo[]>>
```

**Inputs**: None

**Outputs**:
```typescript
// Success
{
  success: true,
  data: [
    {
      id: 1,
      title: "Buy groceries",
      description: "Milk, eggs, bread",
      isCompleted: false,
      createdAt: "2025-12-25T10:30:00.123456"
    },
    {
      id: 2,
      title: "Finish hackathon",
      description: "",
      isCompleted: true,
      createdAt: "2025-12-24T14:20:15.789012"
    }
  ]
}

// Error (storage failure)
{
  success: false,
  error: {
    type: 'StorageError',
    message: 'Could not read tasks file: Permission denied'
  }
}
```

**Behavior**:
- Reads from `~/.todo-cli/tasks.json`
- Deserializes JSON to `Todo[]` (snake_case → camelCase)
- Sorts by ID ascending
- Returns empty array if no tasks exist
- Handles corrupted JSON (backup + fresh start pattern from Phase 1)

**Error Conditions**:
- File permission denied → StorageError
- Corrupted JSON → Backup file, return empty array
- Missing file → Return empty array (no error)

**Phase 1 Mapping**: `repository.get_all() → List[Task]`

**Usage**:
```typescript
// In Server Component (app/page.tsx)
const result = await getTodos();
if (result.success) {
  return <TodoList todos={result.data} />;
}
```

---

### 2. addTodo

**Purpose**: Create a new todo task with validation

**Signature**:
```typescript
async function addTodo(formData: FormData): Promise<ActionResult<Todo>>
```

**Inputs**:
```typescript
// FormData from HTML form or programmatic call
formData = {
  title: string,        // Required, will be trimmed and validated
  description?: string  // Optional, defaults to empty string
}
```

**Outputs**:
```typescript
// Success
{
  success: true,
  data: {
    id: 3,
    title: "New task",
    description: "Task details",
    isCompleted: false,
    createdAt: "2025-12-25T15:45:30.654321"
  }
}

// Validation error (empty title)
{
  success: false,
  error: {
    type: 'ValidationError',
    message: 'Task title cannot be empty or whitespace-only',
    field: 'title'
  }
}

// Storage error
{
  success: false,
  error: {
    type: 'StorageError',
    message: 'Could not save tasks: Disk full'
  }
}
```

**Behavior**:
1. Extract `title` and `description` from FormData
2. Validate with Zod schema (`todoSchema`)
3. Trim title, reject if empty/whitespace-only
4. Read current storage to get `next_id`
5. Create new Todo with auto-increment ID
6. Set `isCompleted: false`, `createdAt: new Date().toISOString()`
7. Append to tasks array
8. Increment `next_id`
9. Atomic write to file (temp + rename)
10. Return created todo

**Validation Rules** (from Phase 1):
- Title MUST NOT be empty after trim
- Title MUST NOT be whitespace-only
- Description can be any string (including empty)

**Error Conditions**:
- Empty/whitespace title → ValidationError
- File write failure → StorageError

**Phase 1 Mapping**: `repository.add(title, description) → Task`

**Usage**:
```typescript
// In Client Component form (AddTodoForm.tsx)
async function handleSubmit(formData: FormData) {
  const result = await addTodo(formData);
  if (result.success) {
    // Show success toast, clear form
  } else {
    // Show error message
  }
}
```

---

### 3. toggleTodo

**Purpose**: Toggle task completion status (true ↔ false)

**Signature**:
```typescript
async function toggleTodo(id: number): Promise<ActionResult<Todo>>
```

**Inputs**:
```typescript
id: number  // Task ID to toggle
```

**Outputs**:
```typescript
// Success
{
  success: true,
  data: {
    id: 1,
    title: "Buy groceries",
    description: "Milk, eggs, bread",
    isCompleted: true,  // Toggled from false
    createdAt: "2025-12-25T10:30:00.123456"
  }
}

// Task not found
{
  success: false,
  error: {
    type: 'TaskNotFoundError',
    message: 'Task with ID 99 not found',
    taskId: 99
  }
}
```

**Behavior**:
1. Read storage file
2. Find task by ID
3. If not found → TaskNotFoundError
4. Toggle `is_completed: !task.is_completed`
5. Atomic write to file
6. Return updated todo (with new completion status)

**Error Conditions**:
- Task ID doesn't exist → TaskNotFoundError
- File write failure → StorageError

**Phase 1 Mapping**: `repository.toggle_completion(task_id) → Task`

**Optimistic Update Pattern**:
```typescript
// In Client Component (TodoItem.tsx)
const [optimisticTodo, setOptimisticTodo] = useOptimistic(todo);

async function handleToggle() {
  // Instant UI update
  setOptimisticTodo({ ...todo, isCompleted: !todo.isCompleted });

  // Server update
  const result = await toggleTodo(todo.id);

  if (!result.success) {
    // Revert on error (automatic with useOptimistic)
    toast.error(result.error.message);
  }
}
```

---

### 4. deleteTodo

**Purpose**: Permanently remove a todo task

**Signature**:
```typescript
async function deleteTodo(id: number): Promise<ActionResult<void>>
```

**Inputs**:
```typescript
id: number  // Task ID to delete
```

**Outputs**:
```typescript
// Success
{
  success: true,
  data: undefined  // No data returned for delete
}

// Task not found
{
  success: false,
  error: {
    type: 'TaskNotFoundError',
    message: 'Task with ID 99 not found',
    taskId: 99
  }
}
```

**Behavior**:
1. Read storage file
2. Find task by ID
3. If not found → TaskNotFoundError
4. Remove task from array
5. Atomic write to file
6. Return success (no data)

**Important**: ID is NOT reused after deletion (next_id continues incrementing)

**Error Conditions**:
- Task ID doesn't exist → TaskNotFoundError
- File write failure → StorageError

**Phase 1 Mapping**: `repository.delete(task_id) → None`

**Optimistic Update Pattern**:
```typescript
// In Client Component (TodoItem.tsx)
const [optimisticDeleted, setOptimisticDeleted] = useOptimistic(false);

async function handleDelete() {
  // Instant UI removal
  setOptimisticDeleted(true);

  // Server delete
  const result = await deleteTodo(todo.id);

  if (!result.success) {
    // Revert on error (show task again)
    setOptimisticDeleted(false);
    toast.error(result.error.message);
  }
}
```

---

### 5. updateTodo

**Purpose**: Update task title and/or description

**Signature**:
```typescript
async function updateTodo(id: number, formData: FormData): Promise<ActionResult<Todo>>
```

**Inputs**:
```typescript
id: number  // Task ID to update
formData = {
  title?: string,        // Optional, if provided must be valid
  description?: string   // Optional, empty string to clear
}
```

**Outputs**:
```typescript
// Success
{
  success: true,
  data: {
    id: 1,
    title: "Buy organic groceries",  // Updated
    description: "Whole Foods",      // Updated
    isCompleted: false,              // Unchanged
    createdAt: "2025-12-25T10:30:00.123456"  // Unchanged
  }
}

// Validation error (empty title)
{
  success: false,
  error: {
    type: 'ValidationError',
    message: 'Task title cannot be empty or whitespace-only',
    field: 'title'
  }
}

// Task not found
{
  success: false,
  error: {
    type: 'TaskNotFoundError',
    message: 'Task with ID 99 not found',
    taskId: 99
  }
}
```

**Behavior**:
1. Read storage file
2. Find task by ID
3. If not found → TaskNotFoundError
4. Extract `title` and `description` from FormData
5. Validate with Zod schema (`todoUpdateSchema`)
6. If `title` provided → validate and trim (same rules as create)
7. If `description` provided → update (can be empty string)
8. Leave omitted fields unchanged
9. Keep `isCompleted` and `createdAt` unchanged
10. Atomic write to file
11. Return updated todo

**Validation Rules**:
- If `title` provided, MUST NOT be empty after trim
- If `title` provided, MUST NOT be whitespace-only
- `description` can be any string
- Both fields are optional (partial update)

**Error Conditions**:
- Task ID doesn't exist → TaskNotFoundError
- Invalid title (if provided) → ValidationError
- File write failure → StorageError

**Phase 1 Mapping**: `repository.update(task_id, title?, description?) → Task`

**Usage**:
```typescript
// In Client Component edit form (TodoEditForm.tsx)
async function handleSubmit(formData: FormData) {
  const result = await updateTodo(todoId, formData);
  if (result.success) {
    // Close edit mode, show success
  } else {
    // Show error message
  }
}
```

---

## Storage Helpers (Internal)

These are NOT exported Server Actions, but internal helper functions:

### readStorage

```typescript
/**
 * Read and parse ~/.todo-cli/tasks.json
 * @internal
 */
async function readStorage(): Promise<TodoStorage>
```

**Behavior**:
- Expand `~` to `process.env.HOME` or `os.homedir()`
- Read file with `fs.readFileSync` (or async variant)
- Parse JSON
- Deserialize tasks (snake_case → camelCase)
- Handle missing file → return `{ next_id: 1, tasks: [] }`
- Handle corrupted JSON → backup + return empty storage

### writeStorage

```typescript
/**
 * Write todos to ~/.todo-cli/tasks.json atomically
 * @internal
 */
async function writeStorage(storage: TodoStorage): Promise<void>
```

**Behavior**:
- Serialize tasks (camelCase → snake_case)
- Write to temp file (`tasks.tmp`)
- Atomic rename to `tasks.json`
- Ensure directory exists (`~/.todo-cli`)
- Throw StorageError on failure

### getStoragePath

```typescript
/**
 * Get absolute path to storage file
 * @internal
 */
function getStoragePath(): string
```

**Returns**: `/home/username/.todo-cli/tasks.json` (platform-specific)

---

## Error Handling Strategy

### Client-Side (Optimistic Updates)

```typescript
// Pattern for all mutations (toggle, delete, update)
async function handleMutation() {
  // 1. Instant UI update (optimistic)
  setOptimisticState(newState);

  // 2. Call Server Action
  const result = await serverAction();

  // 3. Handle errors
  if (!result.success) {
    // useOptimistic automatically reverts
    toast.error(result.error.message);

    // Log for debugging
    console.error('Server action failed:', result.error);
  }
}
```

### Server-Side (Error Responses)

```typescript
// Pattern for all Server Actions
export async function serverAction(...args) {
  try {
    // Validation
    const validated = schema.parse(input);

    // Business logic
    const result = await doSomething(validated);

    // Success response
    return { success: true, data: result };

  } catch (error) {
    // Known error types
    if (error instanceof z.ZodError) {
      return {
        success: false,
        error: {
          type: 'ValidationError',
          message: error.errors[0].message,
          field: error.errors[0].path[0]
        }
      };
    }

    if (error instanceof TaskNotFoundError) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: error.message,
          taskId: error.taskId
        }
      };
    }

    // Unknown errors
    console.error('Unexpected error:', error);
    return {
      success: false,
      error: {
        type: 'UnknownError',
        message: 'An unexpected error occurred'
      }
    };
  }
}
```

---

## Performance Considerations

### Optimistic Updates

All mutations (toggle, delete, update) use optimistic updates:
- UI updates instantly (<100ms - SC-003)
- Server Action runs in background
- Automatic revert on error

### File I/O

- Synchronous reads acceptable (small file, <1ms)
- Async writes preferred (non-blocking)
- Atomic writes prevent corruption

### Caching

- Next.js caches Server Component data automatically
- Use `revalidatePath('/')` after mutations to invalidate cache
- No manual cache management needed

---

## Testing Contract

### Unit Tests (Server Actions)

```typescript
// Example test structure
describe('addTodo', () => {
  it('creates todo with valid title', async () => {
    const formData = new FormData();
    formData.set('title', 'Test task');

    const result = await addTodo(formData);

    expect(result.success).toBe(true);
    expect(result.data.title).toBe('Test task');
    expect(result.data.isCompleted).toBe(false);
  });

  it('rejects empty title', async () => {
    const formData = new FormData();
    formData.set('title', '   ');

    const result = await addTodo(formData);

    expect(result.success).toBe(false);
    expect(result.error.type).toBe('ValidationError');
  });
});
```

### Integration Tests

```typescript
// Test full flow: create → toggle → delete
describe('Todo lifecycle', () => {
  it('completes full CRUD cycle', async () => {
    // Create
    const created = await addTodo(formData);
    const todoId = created.data.id;

    // Toggle
    const toggled = await toggleTodo(todoId);
    expect(toggled.data.isCompleted).toBe(true);

    // Update
    const updated = await updateTodo(todoId, updateFormData);
    expect(updated.data.title).toBe('Updated title');

    // Delete
    const deleted = await deleteTodo(todoId);
    expect(deleted.success).toBe(true);

    // Verify deleted
    const afterDelete = await getTodos();
    expect(afterDelete.data.find(t => t.id === todoId)).toBeUndefined();
  });
});
```

---

## Security Considerations

### Input Validation

- All inputs validated with Zod before processing
- SQL injection: Not applicable (no database)
- XSS: React escapes all output automatically
- Path traversal: Storage path is fixed (`~/.todo-cli/tasks.json`)

### File System Access

- Only reads/writes to `~/.todo-cli/tasks.json`
- No user-provided file paths accepted
- Directory creation restricted to `~/.todo-cli`

### Rate Limiting

- Not implemented (single-user application)
- Consider adding if deployed as multi-user service

---

## Migration Notes

### From Phase 1 CLI

All Server Actions map directly to Phase 1 repository methods:

| Phase 1 Method | Server Action | Notes |
|----------------|---------------|-------|
| `repository.get_all()` | `getTodos()` | Identical behavior |
| `repository.add()` | `addTodo()` | FormData input vs direct args |
| `repository.toggle_completion()` | `toggleTodo()` | Identical behavior |
| `repository.delete()` | `deleteTodo()` | Returns void vs None |
| `repository.update()` | `updateTodo()` | FormData input vs direct args |

### Breaking Changes

None - full compatibility maintained.

### Future Enhancements

Potential additions without breaking changes:
- `bulkDelete(ids: number[])` - Delete multiple tasks
- `searchTodos(query: string)` - Search by title/description
- `getTodoById(id: number)` - Single task retrieval
- `clearCompleted()` - Delete all completed tasks
