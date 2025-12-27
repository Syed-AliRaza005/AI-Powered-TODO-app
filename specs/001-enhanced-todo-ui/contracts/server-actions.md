# Server Actions Contract

**Purpose**: Define all Server Action signatures for CRUD operations and status transitions

## Type Definitions

```typescript
type ActionSuccess<T> = {
  success: true
  data: T
}

type ActionError = {
  success: false
  error: {
    type: 'TaskNotFoundError' | 'ValidationError' | 'StorageError' | 'UnknownError'
    message: string
    field?: string
    taskId?: number
  }
}

type ActionResult<T> = ActionSuccess<T> | ActionError
```

## Existing Server Actions (Phase 1)

### getTodos
**Purpose**: Fetch all todos from storage, sorted by ID

```typescript
export async function getTodos(): Promise<ActionResult<Todo[]>>
```

**Returns**:
- `success: true` with `data: Todo[]` (sorted by id ascending)
- `success: false` with `error` if storage read fails

**Side Effects**: None (read-only)

---

### addTodo
**Purpose**: Create a new todo with title and description

```typescript
export async function addTodo(formData: FormData): Promise<ActionResult<Todo>>
```

**Parameters**:
- `formData.get('title')`: string (required, non-empty after trim)
- `formData.get('description')`: string (optional, defaults to "")

**Validation** (Zod):
```typescript
z.object({
  title: z.string().min(1).transform(v => v.trim()),
  description: z.string().optional().default("")
})
```

**Returns**:
- `success: true` with `data: Todo` (newly created)
- `success: false` with `error.type: 'ValidationError'` if title invalid
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Increments `next_id` in storage
- Writes new task to ~/.todo-cli/tasks.json
- Calls `revalidatePath('/')` to refresh UI

**Default Values**:
```typescript
{
  id: storage.next_id,
  title: validated.title,
  description: validated.description,
  status: 'pending',  // NEW: Explicitly set to pending
  createdAt: new Date().toISOString(),
  lastModified: new Date().toISOString()
}
```

---

### updateTodo
**Purpose**: Update title and/or description of existing todo

```typescript
export async function updateTodo(id: number, formData: FormData): Promise<ActionResult<Todo>>
```

**Parameters**:
- `id`: number (required, must exist)
- `formData.get('title')`: string (optional, non-empty if provided)
- `formData.get('description')`: string (optional)

**Validation** (Zod):
```typescript
z.object({
  title: z.string().min(1).transform(v => v.trim()).optional(),
  description: z.string().optional().transform(v => v ?? "")
})
```

**Returns**:
- `success: true` with `data: Todo` (updated)
- `success: false` with `error.type: 'TaskNotFoundError'` if id not found
- `success: false` with `error.type: 'ValidationError'` if title invalid
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Updates `lastModified` timestamp
- Writes updated task to storage
- Calls `revalidatePath('/')` to refresh UI

---

### deleteTodo
**Purpose**: Permanently delete a todo

```typescript
export async function deleteTodo(id: number): Promise<ActionResult<void>>
```

**Parameters**:
- `id`: number (required, must exist)

**Returns**:
- `success: true` with `data: void`
- `success: false` with `error.type: 'TaskNotFoundError'` if id not found
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Removes task from storage array
- Writes updated tasks to storage
- Calls `revalidatePath('/')` to refresh UI

---

### toggleTodo
**Purpose**: Toggle todo between pending and completed status

```typescript
export async function toggleTodo(id: number): Promise<ActionResult<Todo>>
```

**Parameters**:
- `id`: number (required, must exist)

**Logic**:
```typescript
task.status = task.status === 'completed' ? 'pending' : 'completed'
```

**Returns**:
- `success: true` with `data: Todo` (updated with new status)
- `success: false` with `error.type: 'TaskNotFoundError'` if id not found
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Updates `status` field
- Updates `lastModified` timestamp
- Updates `is_completed` field for Phase 1 compatibility
- Writes updated task to storage
- Calls `revalidatePath('/')` to refresh UI

---

## New Server Actions (Phase 2)

### cancelTodo
**Purpose**: Mark a todo as cancelled (any status → cancelled)

```typescript
export async function cancelTodo(id: number): Promise<ActionResult<Todo>>
```

**Parameters**:
- `id`: number (required, must exist)

**Logic**:
```typescript
task.status = 'cancelled'
```

**Returns**:
- `success: true` with `data: Todo` (updated with cancelled status)
- `success: false` with `error.type: 'TaskNotFoundError'` if id not found
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Sets `status` to 'cancelled'
- Updates `lastModified` timestamp
- Sets `is_completed` to false for Phase 1 compatibility
- Writes updated task to storage
- Calls `revalidatePath('/')` to refresh UI

**UI Integration**:
- Button shown on all tasks (pending, completed, cancelled)
- Confirmation prompt: "Cancel task: {title}?"
- Uses `useOptimistic` for instant UI feedback

---

### restoreTodo
**Purpose**: Restore a cancelled todo back to pending status

```typescript
export async function restoreTodo(id: number): Promise<ActionResult<Todo>>
```

**Parameters**:
- `id`: number (required, must exist and be cancelled)

**Validation**:
```typescript
if (task.status !== 'cancelled') {
  return {
    success: false,
    error: {
      type: 'ValidationError',
      message: 'Can only restore cancelled tasks',
      taskId: id
    }
  }
}
```

**Logic**:
```typescript
task.status = 'pending'
```

**Returns**:
- `success: true` with `data: Todo` (restored to pending)
- `success: false` with `error.type: 'TaskNotFoundError'` if id not found
- `success: false` with `error.type: 'ValidationError'` if task not cancelled
- `success: false` with `error.type: 'StorageError'` if write fails

**Side Effects**:
- Sets `status` to 'pending'
- Updates `lastModified` timestamp
- Sets `is_completed` to false for Phase 1 compatibility
- Writes updated task to storage
- Calls `revalidatePath('/')` to refresh UI

**UI Integration**:
- Button shown only on cancelled tasks
- Label: "Restore" or "Restore to Pending"
- Uses `useOptimistic` for instant UI feedback

---

## Error Handling Patterns

### Validation Errors
```typescript
if (error instanceof ZodError) {
  return {
    success: false,
    error: {
      type: 'ValidationError',
      message: error.issues[0]?.message || 'Validation failed',
      field: error.issues[0]?.path[0] as string
    }
  }
}
```

### Not Found Errors
```typescript
if (!task) {
  return {
    success: false,
    error: {
      type: 'TaskNotFoundError',
      message: `Task with ID ${id} not found`,
      taskId: id
    }
  }
}
```

### Storage Errors
```typescript
try {
  writeStorage(storage)
} catch (error) {
  return {
    success: false,
    error: {
      type: 'StorageError',
      message: `Could not save task: ${error}`
    }
  }
}
```

---

## Implementation Checklist

- [ ] Add `cancelTodo` Server Action to `/app/actions/todos.ts`
- [ ] Add `restoreTodo` Server Action to `/app/actions/todos.ts`
- [ ] Update `addTodo` to set `status: 'pending'` explicitly
- [ ] Update `toggleTodo` to use `status` field instead of `isCompleted`
- [ ] Update all actions to maintain `is_completed` field for compatibility
- [ ] Update all actions to set `lastModified` timestamp on changes
- [ ] Update return types in `lib/types.ts` with new `ActionResult` patterns
- [ ] Add unit tests for new Server Actions
- [ ] Add integration tests for status transitions
- [ ] Verify Phase 1 CLI can still read/write tasks correctly
