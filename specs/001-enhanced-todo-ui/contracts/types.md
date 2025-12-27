# TypeScript Types Contract

**Purpose**: Define all TypeScript interfaces, types, and enums for the enhanced UI

## Core Domain Types

### Task Status
```typescript
/**
 * Tri-state enum for task status.
 * Replaces boolean `isCompleted` from Phase 1.
 */
type TaskStatus = 'pending' | 'completed' | 'cancelled'
```

**Usage**:
- `'pending'`: Task not yet started or in progress
- `'completed'`: Task finished successfully
- `'cancelled'`: Task abandoned or no longer relevant

---

### Todo Entity
```typescript
/**
 * Core task entity with extended status support.
 * Compatible with Phase 1 CLI via serialization layer.
 */
interface Todo {
  /** Auto-incremented unique identifier */
  id: number

  /** Task title, required, non-empty after trim */
  title: string

  /** Optional task description, defaults to empty string */
  description: string

  /** Current status (pending/completed/cancelled) */
  status: TaskStatus

  /** ISO 8601 timestamp of creation */
  createdAt: string

  /** ISO 8601 timestamp of last modification (NEW in Phase 2) */
  lastModified?: string
}
```

---

### Storage Format (File System)
```typescript
/**
 * File storage schema for ~/.todo-cli/tasks.json
 * Maintains Phase 1 compatibility with snake_case fields.
 */
interface TodoStorage {
  /** Next available task ID (auto-increment) */
  next_id: number

  /** Array of persisted tasks */
  tasks: StoredTask[]
}

interface StoredTask {
  id: number
  title: string
  description: string

  /** Phase 1 field: boolean completion status (for CLI compat) */
  is_completed: boolean

  /** Phase 1 field: snake_case timestamp */
  created_at: string

  /** Phase 2 field: tri-state status (NEW) */
  status?: TaskStatus

  /** Phase 2 field: snake_case last modified timestamp (NEW) */
  last_modified?: string
}
```

**Serialization Rules**:
```typescript
// Todo (UI) → StoredTask (File)
function serializeTodo(todo: Todo): StoredTask {
  return {
    id: todo.id,
    title: todo.title,
    description: todo.description,
    is_completed: todo.status === 'completed',  // Backward compat
    created_at: todo.createdAt,
    status: todo.status,
    last_modified: todo.lastModified
  }
}

// StoredTask (File) → Todo (UI)
function deserializeTodo(stored: StoredTask): Todo {
  return {
    id: stored.id,
    title: stored.title,
    description: stored.description,
    // Priority: status field > is_completed fallback > default pending
    status: stored.status ?? (stored.is_completed ? 'completed' : 'pending'),
    createdAt: stored.created_at,
    lastModified: stored.last_modified
  }
}
```

---

## Server Action Types

### Action Result (Union Type)
```typescript
/**
 * Standardized result type for all Server Actions.
 * Discriminated union for type-safe error handling.
 */
type ActionResult<T> = ActionSuccess<T> | ActionError

type ActionSuccess<T> = {
  success: true
  data: T
}

type ActionError = {
  success: false
  error: ErrorPayload
}
```

### Error Payload
```typescript
/**
 * Structured error information from Server Actions.
 */
interface ErrorPayload {
  /** Error category for client-side handling */
  type: ErrorType

  /** Human-readable error message */
  message: string

  /** Optional field name for validation errors */
  field?: string

  /** Optional task ID for not-found errors */
  taskId?: number
}

type ErrorType =
  | 'TaskNotFoundError'
  | 'ValidationError'
  | 'StorageError'
  | 'UnknownError'
```

**Usage Pattern**:
```typescript
const result = await addTodo(formData)

if (result.success) {
  console.log('Created:', result.data.title)
} else {
  console.error(result.error.type, result.error.message)
}
```

---

## Form Data Types

### Todo Creation
```typescript
/**
 * Input data for creating a new todo.
 * Validated with Zod before processing.
 */
interface TodoFormData {
  title: string
  description?: string
}
```

### Todo Update
```typescript
/**
 * Partial input data for updating a todo.
 * All fields optional (only provided fields updated).
 */
interface TodoUpdateData {
  title?: string
  description?: string
}
```

---

## UI State Types

### Theme Management
```typescript
/**
 * User's theme preference with system auto-detect support.
 */
type ThemeMode = 'light' | 'dark' | 'system'

interface ThemePreference {
  mode: ThemeMode
}

/**
 * Complete theme state including computed values.
 */
interface ThemeState extends ThemePreference {
  /** Detected from OS/browser preference */
  systemTheme: 'light' | 'dark'

  /** Computed: mode === 'system' ? systemTheme : mode */
  effectiveTheme: 'light' | 'dark'
}
```

**localStorage Schema**:
```json
// Key: "todo-theme-preference"
{ "mode": "dark" }
```

---

### Sidebar Management
```typescript
/**
 * Sidebar visibility state with responsive behavior.
 */
interface SidebarState {
  /** User's preference (desktop only) */
  isOpen: boolean
}

/**
 * Extended state with computed values.
 */
interface SidebarStateExtended extends SidebarState {
  /** Viewport is mobile (<768px) */
  isMobile: boolean

  /** Effective visibility (false on mobile override) */
  effectiveIsOpen: boolean
}
```

**localStorage Schema**:
```json
// Key: "todo-sidebar-state"
{ "isOpen": true }
```

---

### Search Management
```typescript
/**
 * Search input state with debouncing.
 */
interface SearchState {
  /** Raw user input (immediate updates) */
  query: string

  /** Debounced value (300ms delay) */
  debouncedQuery: string
}

/**
 * Search results with computed values.
 */
interface SearchResults {
  /** Filtered todo list */
  filteredTodos: Todo[]

  /** Number of matches */
  matchCount: number
}

/**
 * Text highlighting data.
 */
interface HighlightRange {
  start: number
  end: number
}

interface HighlightMatch {
  /** Original text */
  text: string

  /** Text with <mark> React nodes inserted */
  highlighted: React.ReactNode
}
```

---

## Component Props Types

### TodoList
```typescript
interface TodoListProps {
  /** All todos (pre-filtered by search if applicable) */
  todos: Todo[]

  /** Active search query for highlighting */
  searchQuery?: string
}
```

### TodoItem
```typescript
interface TodoItemProps {
  /** Todo to display */
  todo: Todo

  /** Search query for text highlighting */
  searchQuery?: string

  /** Called after status change (optimistic update) */
  onToggle?: (id: number) => void

  /** Called after cancel (optimistic update) */
  onCancel?: (id: number) => void

  /** Called after restore (optimistic update) */
  onRestore?: (id: number) => void

  /** Called after delete (optimistic update) */
  onDelete?: (id: number) => void
}
```

### AddTodoForm
```typescript
interface AddTodoFormProps {
  /** Called after successful todo creation */
  onSuccess?: (todo: Todo) => void

  /** Called on form submission error */
  onError?: (error: ErrorPayload) => void
}
```

### SearchBar
```typescript
interface SearchBarProps {
  /** All todos to search within */
  todos: Todo[]

  /** Called when filtered results change */
  onSearchResults?: (results: SearchResults) => void

  /** Placeholder text */
  placeholder?: string
}
```

### StatusSection
```typescript
interface StatusSectionProps {
  /** Section title (e.g., "Pending", "Completed", "Cancelled") */
  title: string

  /** Status to filter by */
  status: TaskStatus

  /** All todos (pre-filtered by search if applicable) */
  todos: Todo[]

  /** Search query for highlighting */
  searchQuery?: string

  /** Custom empty state message */
  emptyMessage?: string

  /** Custom color/styling for section */
  variant?: 'pending' | 'completed' | 'cancelled'
}
```

### ThemeToggle
```typescript
interface ThemeToggleProps {
  /** Optional custom icon size */
  iconSize?: number

  /** Optional custom labels */
  labels?: {
    light: string
    dark: string
    system: string
  }
}
```

### Sidebar
```typescript
interface SidebarProps {
  /** Sidebar content */
  children: React.ReactNode

  /** Optional header content */
  header?: React.ReactNode

  /** Optional footer content */
  footer?: React.ReactNode

  /** Animation duration (ms) */
  animationDuration?: number
}
```

---

## Utility Types

### Grouped Todos
```typescript
/**
 * Todos organized by status for rendering sections.
 */
interface GroupedTodos {
  pending: Todo[]
  completed: Todo[]
  cancelled: Todo[]
}

/**
 * Helper to group todos by status.
 */
function groupTodosByStatus(todos: Todo[]): GroupedTodos {
  return {
    pending: todos.filter(t => t.status === 'pending'),
    completed: todos.filter(t => t.status === 'completed'),
    cancelled: todos.filter(t => t.status === 'cancelled')
  }
}
```

### Status Transition Map
```typescript
/**
 * Valid status transitions for state machine validation.
 */
type StatusTransition = [from: TaskStatus, to: TaskStatus]

const VALID_TRANSITIONS: StatusTransition[] = [
  ['pending', 'completed'],
  ['pending', 'cancelled'],
  ['completed', 'pending'],
  ['completed', 'cancelled'],
  ['cancelled', 'pending']
]

function isValidTransition(from: TaskStatus, to: TaskStatus): boolean {
  return VALID_TRANSITIONS.some(([f, t]) => f === from && t === to)
}
```

---

## Type Guards

```typescript
/**
 * Check if ActionResult is success.
 */
function isActionSuccess<T>(result: ActionResult<T>): result is ActionSuccess<T> {
  return result.success === true
}

/**
 * Check if ActionResult is error.
 */
function isActionError<T>(result: ActionResult<T>): result is ActionError {
  return result.success === false
}

/**
 * Check if error is specific type.
 */
function isValidationError(error: ErrorPayload): boolean {
  return error.type === 'ValidationError'
}

function isNotFoundError(error: ErrorPayload): boolean {
  return error.type === 'TaskNotFoundError'
}
```

---

## Zod Schema Types

```typescript
/**
 * Infer types from Zod schemas for consistency.
 */
import { z } from 'zod'

const todoCreateSchema = z.object({
  title: z.string().min(1).transform(v => v.trim()),
  description: z.string().optional().default("")
})

const todoUpdateSchema = z.object({
  title: z.string().min(1).transform(v => v.trim()).optional(),
  description: z.string().optional().transform(v => v ?? "")
})

/** Inferred type from schema */
type TodoCreateInput = z.infer<typeof todoCreateSchema>

/** Inferred type from schema */
type TodoUpdateInput = z.infer<typeof todoUpdateSchema>
```

---

## React Hook Types

```typescript
/**
 * Return type for useLocalStorage hook.
 */
type UseLocalStorageReturn<T> = [
  value: T,
  setValue: (value: T | ((prev: T) => T)) => void
]

/**
 * Return type for useSearch hook.
 */
interface UseSearchReturn {
  query: string
  setQuery: (q: string) => void
  filteredTodos: Todo[]
  highlightText: (text: string) => React.ReactNode
}

/**
 * Return type for useTheme hook.
 */
interface UseThemeReturn {
  theme: ThemeMode
  setTheme: (mode: ThemeMode) => void
  effectiveTheme: 'light' | 'dark'
  systemTheme: 'light' | 'dark'
}

/**
 * Return type for useSidebar hook.
 */
interface UseSidebarReturn {
  isOpen: boolean
  toggle: () => void
  open: () => void
  close: () => void
}
```

---

## CSS Variable Types (for TypeScript CSS-in-JS if needed)

```typescript
/**
 * CSS custom property names used in theme system.
 */
type CSSVariableName =
  | '--bg-primary'
  | '--bg-secondary'
  | '--text-primary'
  | '--text-secondary'
  | '--border-color'
  | '--accent-color'
  | '--success-color'
  | '--warning-color'
  | '--error-color'

/**
 * Theme color values.
 */
interface ThemeColors {
  bgPrimary: string
  bgSecondary: string
  textPrimary: string
  textSecondary: string
  borderColor: string
  accentColor: string
  successColor: string
  warningColor: string
  errorColor: string
}
```

---

## Export Summary

**Core Types** (`/lib/types.ts`):
- `TaskStatus`
- `Todo`
- `TodoStorage`, `StoredTask`
- `ActionResult`, `ActionSuccess`, `ActionError`, `ErrorPayload`
- `TodoFormData`, `TodoUpdateData`

**UI State Types** (`/lib/types.ts`):
- `ThemeMode`, `ThemePreference`, `ThemeState`
- `SidebarState`, `SidebarStateExtended`
- `SearchState`, `SearchResults`, `HighlightRange`, `HighlightMatch`
- `GroupedTodos`

**Component Props** (`/lib/types.ts` or colocated):
- All `*Props` interfaces for components

**Hook Types** (`/lib/hooks/*.ts`):
- All `Use*Return` interfaces

**Type Guards & Utilities** (`/lib/utils.ts`):
- `isActionSuccess`, `isActionError`
- `isValidationError`, `isNotFoundError`
- `isValidTransition`
- `groupTodosByStatus`

---

## Implementation Checklist

- [ ] Create `/lib/types.ts` with all core types
- [ ] Export all types from single entry point
- [ ] Enable `strict` mode in `tsconfig.json`
- [ ] Add `noUncheckedIndexedAccess` for safer array access
- [ ] Ensure no `any` types (except explicitly justified)
- [ ] Add JSDoc comments for all public interfaces
- [ ] Verify type inference works correctly with Zod schemas
- [ ] Test discriminated unions with TypeScript narrowing
- [ ] Validate serialization/deserialization type safety
- [ ] Document breaking changes from Phase 1 (isCompleted → status)
