# Data Model: Enhanced Todo UI

**Date**: 2025-12-26
**Purpose**: Define all data entities, relationships, validation rules, and state transitions for the enhanced UI

## Core Entities

### 1. Todo (Extended)

**Description**: Represents a single task/todo item. Extended from Phase 1 to support "cancelled" status.

**Attributes**:
```typescript
interface Todo {
  id: number                    // Auto-incremented unique identifier (Phase 1)
  title: string                 // Task title, required, min 1 char after trim (Phase 1)
  description: string           // Task description, optional, defaults to "" (Phase 1)
  status: TaskStatus            // NEW: "pending" | "completed" | "cancelled"
  createdAt: string             // ISO 8601 timestamp (Phase 1)
  lastModified?: string         // NEW: ISO 8601 timestamp of last update
}

type TaskStatus = 'pending' | 'completed' | 'cancelled'
```

**Validation Rules**:
- `id`: Positive integer, auto-assigned by system
- `title`: Non-empty string after trimming whitespace (Zod: `z.string().min(1).transform(v => v.trim())`)
- `description`: String, defaults to empty string (Zod: `z.string().default("")`)
- `status`: Must be one of three enum values (Zod: `z.enum(["pending", "completed", "cancelled"])`)
- `createdAt`: Valid ISO 8601 date string (Zod: `z.string().datetime()`)
- `lastModified`: Optional valid ISO 8601 date string (Zod: `z.string().datetime().optional()`)

**State Transitions**:
```
pending ──toggle──> completed
   │
   └──cancel──> cancelled

completed ──toggle──> pending
     │
     └──cancel──> cancelled (rare but allowed)

cancelled ──restore──> pending
```

**Relationships**:
- Grouped by status for UI display (StatusSection component)
- Filterable by search query (SearchBar component)
- Sortable by `id` (default), `createdAt`, or `lastModified`

**Migration from Phase 1**:
```typescript
// Old schema (Phase 1)
interface OldTodo {
  id: number
  title: string
  description: string
  is_completed: boolean  // snake_case for file storage
  created_at: string
}

// Migration logic
function migrateTask(old: OldTodo): Todo {
  return {
    id: old.id,
    title: old.title,
    description: old.description,
    status: old.is_completed ? 'completed' : 'pending',  // Default migration
    createdAt: old.created_at,
    lastModified: undefined  // Not tracked in Phase 1
  }
}
```

**File Storage Format** (~/.todo-cli/tasks.json):
```json
{
  "next_id": 4,
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "is_completed": false,
      "created_at": "2025-12-26T10:00:00Z",
      "status": "pending",
      "last_modified": "2025-12-26T10:00:00Z"
    },
    {
      "id": 2,
      "title": "Write docs",
      "description": "",
      "is_completed": false,
      "created_at": "2025-12-26T11:00:00Z",
      "status": "cancelled",
      "last_modified": "2025-12-26T12:00:00Z"
    }
  ]
}
```

**Backward Compatibility**:
- Phase 1 CLI can still read `is_completed` field (ignored by Phase 2 UI)
- Phase 2 UI reads `status` if present, falls back to `is_completed` for migration
- Writing: Phase 2 UI writes both `status` and `is_completed` for compatibility

---

### 2. Theme Preference (New)

**Description**: User's theme selection for light/dark mode.

**Attributes**:
```typescript
interface ThemePreference {
  mode: ThemeMode
}

type ThemeMode = 'light' | 'dark' | 'system'
```

**Validation Rules**:
- `mode`: Must be one of three enum values (Zod: `z.enum(["light", "dark", "system"])`)

**Persistence**:
- Stored in browser `localStorage` with key: `"todo-theme-preference"`
- Serialized as JSON string: `'{"mode":"dark"}'`
- Default: `"system"` (follows OS preference via `prefers-color-scheme`)

**State Management**:
- Client-side only (not persisted to file)
- Synced across browser tabs via `storage` event listener
- Applied to `<html>` element: `document.documentElement.classList.toggle('dark', effectiveMode === 'dark')`

**Derived Values**:
```typescript
interface ThemeState extends ThemePreference {
  systemTheme: 'light' | 'dark'     // Detected from media query
  effectiveTheme: 'light' | 'dark'  // Computed: mode === 'system' ? systemTheme : mode
}
```

---

### 3. Sidebar State (New)

**Description**: Visibility state of the collapsible sidebar.

**Attributes**:
```typescript
interface SidebarState {
  isOpen: boolean
}
```

**Validation Rules**:
- `isOpen`: Boolean value

**Persistence**:
- Stored in browser `localStorage` with key: `"todo-sidebar-state"`
- Serialized as JSON string: `'{"isOpen":true}'`
- Default: `true` on desktop (>=768px), `false` on mobile (<768px)

**Responsive Behavior**:
```typescript
// Sidebar auto-closes on mobile viewport
const effectiveIsOpen = isMobile ? false : storedIsOpen
```

**State Management**:
- Client-side only (not persisted to file)
- Overridden by viewport width: force closed on mobile
- Animated via CSS transitions (300ms slide-in/out)

---

### 4. Search Query (New)

**Description**: Active search filter and matched results.

**Attributes**:
```typescript
interface SearchState {
  query: string              // Raw user input
  debouncedQuery: string     // Debounced value (300ms delay)
}

interface SearchResults {
  filteredTodos: Todo[]      // Tasks matching debounced query
  matchCount: number         // Number of matches
}
```

**Validation Rules**:
- `query`: Any string (trimmed before filtering)
- `debouncedQuery`: Derived from `query` with 300ms debounce

**Search Algorithm**:
```typescript
function filterTasksBySearch(todos: Todo[], query: string): Todo[] {
  const lowerQuery = query.toLowerCase().trim()

  if (!lowerQuery) return todos

  return todos.filter(task =>
    task.title.toLowerCase().includes(lowerQuery) ||
    task.description.toLowerCase().includes(lowerQuery)
  )
}
```

**Highlighting Data**:
```typescript
interface HighlightMatch {
  text: string
  highlighted: React.ReactNode  // Text with <mark> tags inserted
}

// Computed per task for display
function highlightText(text: string, query: string): React.ReactNode {
  // Returns array of [string, <mark>, string, <mark>, ...] nodes
}
```

**State Management**:
- Ephemeral (not persisted)
- Managed in SearchBar component via `useState` + `useDebounce`
- Filtered results passed down to child components

---

## Entity Relationships

### Diagram

```
┌─────────────────┐
│      Todo       │
│  (Core Entity)  │
├─────────────────┤
│ id              │
│ title           │
│ description     │
│ status ────────────┐
│ createdAt       │  │
│ lastModified    │  │
└─────────────────┘  │
                     │
                     ▼
            ┌────────────────┐
            │   TaskStatus   │
            │  (Enum Value)  │
            ├────────────────┤
            │ "pending"      │───► StatusSection (Pending)
            │ "completed"    │───► StatusSection (Completed)
            │ "cancelled"    │───► StatusSection (Cancelled)
            └────────────────┘

┌──────────────────┐          ┌──────────────────┐
│ ThemePreference  │          │  SidebarState    │
│ (localStorage)   │          │ (localStorage)   │
├──────────────────┤          ├──────────────────┤
│ mode: ThemeMode  │          │ isOpen: boolean  │
└──────────────────┘          └──────────────────┘
        │                              │
        │                              │
        ▼                              ▼
    <html class="dark">          <Sidebar isOpen={true}>
    (DOM attribute)              (Component prop)

┌──────────────────┐
│   SearchState    │
│   (Component)    │
├──────────────────┤
│ query            │
│ debouncedQuery   │
└──────────────────┘
        │
        │ filters
        ▼
    Todo[] ────► filteredTodos (SearchResults)
```

### Grouping Rules

**By Status** (Primary Display):
```typescript
interface GroupedTodos {
  pending: Todo[]      // status === 'pending'
  completed: Todo[]    // status === 'completed'
  cancelled: Todo[]    // status === 'cancelled'
}

function groupTodosByStatus(todos: Todo[]): GroupedTodos {
  return {
    pending: todos.filter(t => t.status === 'pending'),
    completed: todos.filter(t => t.status === 'completed'),
    cancelled: todos.filter(t => t.status === 'cancelled')
  }
}
```

**By Search** (Filtered Display):
```typescript
// Search applies AFTER status grouping
function getFilteredGroupedTodos(todos: Todo[], query: string): GroupedTodos {
  const filtered = filterTasksBySearch(todos, query)
  return groupTodosByStatus(filtered)
}
```

---

## Validation Schemas (Zod)

### Todo Creation
```typescript
const todoCreateSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(v => v.trim())
    .refine(v => v.length > 0, "Title cannot be whitespace only"),
  description: z.string()
    .optional()
    .default("")
    .transform(v => v || "")
})
```

### Todo Update
```typescript
const todoUpdateSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(v => v.trim())
    .refine(v => v.length > 0, "Title cannot be whitespace only")
    .optional(),
  description: z.string()
    .optional()
    .transform(v => v ?? "")
})
```

### Status Transition
```typescript
const statusTransitionSchema = z.object({
  from: z.enum(["pending", "completed", "cancelled"]),
  to: z.enum(["pending", "completed", "cancelled"])
}).refine(data => {
  // Validate allowed transitions
  const allowed = [
    ['pending', 'completed'],
    ['pending', 'cancelled'],
    ['completed', 'pending'],
    ['completed', 'cancelled'],
    ['cancelled', 'pending']
  ]
  return allowed.some(([f, t]) => f === data.from && t === data.to)
}, "Invalid status transition")
```

---

## Storage Layer

### File Format (Backward Compatible)

**Phase 2 writes both new and old formats**:
```json
{
  "next_id": 10,
  "tasks": [
    {
      "id": 1,
      "title": "Task title",
      "description": "Description",
      "is_completed": false,        // Phase 1 format (for CLI compat)
      "created_at": "2025-12-26T...",
      "status": "pending",          // Phase 2 format (NEW)
      "last_modified": "2025-12-26T..."  // Phase 2 format (NEW)
    }
  ]
}
```

**Reading Priority**:
1. Check for `status` field (Phase 2)
2. Fall back to `is_completed` field (Phase 1)
3. Default to `"pending"` if neither exists

**Writing Strategy**:
- Always write both `status` and `is_completed` for compatibility
- Sync logic: `is_completed = (status === 'completed')`

### localStorage Schema

**Theme Preference**:
```typescript
// Key: "todo-theme-preference"
{
  "mode": "dark" | "light" | "system"
}
```

**Sidebar State**:
```typescript
// Key: "todo-sidebar-state"
{
  "isOpen": true | false
}
```

---

## State Transitions & Business Logic

### Status Change Rules

**Toggle (pending ↔ completed)**:
```typescript
function toggleTodoStatus(todo: Todo): TaskStatus {
  return todo.status === 'completed' ? 'pending' : 'completed'
}
```

**Cancel** (any → cancelled):
```typescript
function cancelTodo(todo: Todo): TaskStatus {
  return 'cancelled'
}
```

**Restore** (cancelled → pending):
```typescript
function restoreTodo(todo: Todo): TaskStatus {
  if (todo.status !== 'cancelled') {
    throw new Error('Can only restore cancelled tasks')
  }
  return 'pending'
}
```

### Timestamp Rules

**On Creation**:
```typescript
{
  createdAt: new Date().toISOString(),
  lastModified: new Date().toISOString()
}
```

**On Update** (title, description, or status change):
```typescript
{
  lastModified: new Date().toISOString()
}
```

**On Delete**:
- Task removed entirely (no soft delete, no archive)

---

## Summary

### New Fields
- `Todo.status`: Replaces boolean `isCompleted` with tri-state enum
- `Todo.lastModified`: Timestamp tracking for sort/audit
- `ThemePreference`: Client-only localStorage entity
- `SidebarState`: Client-only localStorage entity
- `SearchState`: Ephemeral client-only state

### Backward Compatibility
- File format writes both `status` and `is_completed`
- Read priority: `status` > `is_completed` > default "pending"
- Phase 1 CLI can continue reading/writing without breaking

### Validation
- All user inputs validated with Zod schemas
- Status transitions validated at runtime
- Search queries sanitized (trim, lowercase)

### Next Steps
- Generate contracts/ directory with TypeScript interfaces
- Create quickstart.md with setup instructions
- Update agent context with new entity information
