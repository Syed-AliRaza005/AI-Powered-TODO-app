# Custom Hooks Contract

**Purpose**: Define all custom React hooks for client-side state management

## Utility Hooks

### useLocalStorage
**Purpose**: Sync state with browser localStorage, with type safety

```typescript
function useLocalStorage<T>(
  key: string,
  initialValue: T
): [T, (value: T | ((prev: T) => T)) => void]
```

**Parameters**:
- `key`: localStorage key (string)
- `initialValue`: Default value if key doesn't exist

**Returns**: Tuple of `[value, setValue]` (same API as `useState`)

**Behavior**:
1. On mount: Read from localStorage, parse JSON, fall back to initialValue
2. On setValue: Update state AND write to localStorage
3. Handle storage events: Sync across browser tabs
4. Handle errors: Fall back to in-memory state if localStorage unavailable

**Implementation Notes**:
```typescript
useEffect(() => {
  // Sync across tabs
  const handleStorageChange = (e: StorageEvent) => {
    if (e.key === key && e.newValue) {
      setValue(JSON.parse(e.newValue))
    }
  }

  window.addEventListener('storage', handleStorageChange)
  return () => window.removeEventListener('storage', handleStorageChange)
}, [key])
```

**Edge Cases**:
- localStorage quota exceeded: Fall back to memory-only
- Invalid JSON in localStorage: Reset to initialValue
- Safari private mode: localStorage throws, catch and use memory

---

### useDebounce
**Purpose**: Debounce a rapidly changing value with configurable delay

```typescript
function useDebounce<T>(value: T, delay?: number): T
```

**Parameters**:
- `value`: Value to debounce (any type)
- `delay`: Milliseconds to wait (default: 300)

**Returns**: Debounced value (same type as input)

**Behavior**:
1. Returns initial value immediately
2. Sets timer on every value change
3. Clears previous timer
4. Updates debounced value after delay expires

**Implementation Notes**:
```typescript
useEffect(() => {
  const timer = setTimeout(() => setDebouncedValue(value), delay)
  return () => clearTimeout(timer)
}, [value, delay])
```

**Usage Example**:
```typescript
const [query, setQuery] = useState('')
const debouncedQuery = useDebounce(query, 300)

useEffect(() => {
  // This only runs 300ms after user stops typing
  performSearch(debouncedQuery)
}, [debouncedQuery])
```

---

### useMediaQuery
**Purpose**: React to CSS media query changes with SSR safety

```typescript
function useMediaQuery(query: string): boolean
```

**Parameters**:
- `query`: CSS media query string (e.g., "(max-width: 768px)")

**Returns**: Boolean indicating if query matches

**Behavior**:
1. Returns `false` during SSR (server-side rendering)
2. On mount: Create MediaQueryList and check initial state
3. Add listener for changes
4. Update state when query match changes
5. Clean up listener on unmount

**Implementation Notes**:
```typescript
// SSR safety
if (typeof window === 'undefined') return false

const mediaQuery = window.matchMedia(query)
const [matches, setMatches] = useState(mediaQuery.matches)

useEffect(() => {
  const handler = (e: MediaQueryListEvent) => setMatches(e.matches)
  mediaQuery.addEventListener('change', handler)
  return () => mediaQuery.removeEventListener('change', handler)
}, [query])
```

**Common Queries**:
- `"(max-width: 768px)"`: Mobile viewport
- `"(prefers-color-scheme: dark)"`: System theme preference
- `"(prefers-reduced-motion: reduce)"`: Accessibility preference

---

## Feature Hooks

### useSearch
**Purpose**: Manage search state with debouncing and filtering

```typescript
function useSearch(todos: Todo[]): {
  query: string
  setQuery: (q: string) => void
  filteredTodos: Todo[]
  highlightText: (text: string) => React.ReactNode
}
```

**Parameters**:
- `todos`: Array of all todos to search within

**Returns**:
- `query`: Raw user input (immediate updates)
- `setQuery`: Function to update query
- `filteredTodos`: Filtered todo list (debounced, 300ms)
- `highlightText`: Function to highlight matches in text

**Behavior**:
1. User types in search bar → `query` updates immediately (input controlled)
2. `query` is debounced (300ms) → `debouncedQuery` updates after delay
3. `debouncedQuery` filters `todos` → `filteredTodos` updates
4. `highlightText` uses `debouncedQuery` to insert `<mark>` tags

**Implementation Notes**:
```typescript
const [query, setQuery] = useState('')
const debouncedQuery = useDebounce(query, 300)

const filteredTodos = useMemo(() => {
  if (!debouncedQuery.trim()) return todos

  const lower = debouncedQuery.toLowerCase()
  return todos.filter(t =>
    t.title.toLowerCase().includes(lower) ||
    t.description.toLowerCase().includes(lower)
  )
}, [todos, debouncedQuery])

const highlightText = useCallback((text: string) => {
  // ... insert <mark> tags around matches
}, [debouncedQuery])
```

**Performance Considerations**:
- `useMemo` prevents re-filtering on every render
- `useCallback` prevents `highlightText` recreation
- Debouncing avoids excessive filtering during typing

---

### useTheme
**Purpose**: Manage theme toggle with localStorage and system preference

```typescript
function useTheme(): {
  theme: ThemeMode
  setTheme: (mode: ThemeMode) => void
  effectiveTheme: 'light' | 'dark'
  systemTheme: 'light' | 'dark'
}
```

**Returns**:
- `theme`: User's explicit choice ("light" | "dark" | "system")
- `setTheme`: Function to update theme preference
- `effectiveTheme`: Computed theme for UI ("light" | "dark")
- `systemTheme`: OS/browser theme preference

**Behavior**:
1. Read from localStorage on mount (default: "system")
2. Detect system theme via media query: `(prefers-color-scheme: dark)`
3. Compute effective theme: `mode === 'system' ? systemTheme : mode`
4. Apply to DOM: `document.documentElement.classList.toggle('dark', effectiveTheme === 'dark')`
5. Save user choice to localStorage
6. Listen for system theme changes

**Implementation Notes**:
```typescript
const [theme, setTheme] = useLocalStorage<ThemeMode>('todo-theme-preference', 'system')
const systemTheme = useMediaQuery('(prefers-color-scheme: dark)') ? 'dark' : 'light'

const effectiveTheme = theme === 'system' ? systemTheme : theme

useEffect(() => {
  document.documentElement.classList.toggle('dark', effectiveTheme === 'dark')
}, [effectiveTheme])
```

**UI Integration**:
- ThemeToggle component cycles through: light → dark → system → light
- Icon shows current mode: Sun (light), Moon (dark), Monitor (system)
- Smooth CSS transition on theme change (300ms)

---

### useSidebar
**Purpose**: Manage sidebar visibility with responsive behavior

```typescript
function useSidebar(): {
  isOpen: boolean
  toggle: () => void
  open: () => void
  close: () => void
}
```

**Returns**:
- `isOpen`: Current visibility state (respects mobile override)
- `toggle`: Toggle open/closed
- `open`: Force open (if not mobile)
- `close`: Force close

**Behavior**:
1. Read from localStorage on mount (default: true on desktop)
2. Detect mobile viewport via media query: `(max-width: 768px)`
3. Override state on mobile: force `isOpen = false`
4. Save user preference to localStorage (only on desktop)
5. Auto-close on viewport resize to mobile

**Implementation Notes**:
```typescript
const [storedIsOpen, setStoredIsOpen] = useLocalStorage('todo-sidebar-state', true)
const isMobile = useMediaQuery('(max-width: 768px)')

// Force closed on mobile
const isOpen = isMobile ? false : storedIsOpen

const toggle = useCallback(() => {
  if (!isMobile) setStoredIsOpen(!storedIsOpen)
}, [isMobile, storedIsOpen])

// Auto-close when resizing to mobile
useEffect(() => {
  if (isMobile && storedIsOpen) {
    setStoredIsOpen(false)
  }
}, [isMobile])
```

**Responsive Breakpoint**:
- Desktop (>=768px): Sidebar toggleable, state persisted
- Mobile (<768px): Sidebar always closed, shown as overlay when toggled

**Keyboard Navigation**:
- Escape key: Close sidebar (if open)
- Focus trap: When sidebar overlay open on mobile

---

## Hook Composition

### Example: SearchBar Component

```typescript
function SearchBar({ todos }: { todos: Todo[] }) {
  const { query, setQuery, filteredTodos, highlightText } = useSearch(todos)

  return (
    <div>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search tasks..."
      />
      <p>{filteredTodos.length} results</p>
    </div>
  )
}
```

### Example: ThemeToggle Component

```typescript
function ThemeToggle() {
  const { theme, setTheme, effectiveTheme } = useTheme()

  const handleToggle = () => {
    const next = theme === 'light' ? 'dark' : theme === 'dark' ? 'system' : 'light'
    setTheme(next)
  }

  return (
    <button onClick={handleToggle} aria-label={`Theme: ${theme}`}>
      {effectiveTheme === 'dark' ? <Moon /> : <Sun />}
      {theme === 'system' && <span>Auto</span>}
    </button>
  )
}
```

### Example: Sidebar Component

```typescript
function Sidebar() {
  const { isOpen, toggle, close } = useSidebar()

  return (
    <>
      <button onClick={toggle} aria-label="Toggle sidebar">
        <Menu />
      </button>

      <aside className={`sidebar ${isOpen ? 'open' : 'closed'}`}>
        <button onClick={close} aria-label="Close sidebar">
          <X />
        </button>
        {/* Sidebar content */}
      </aside>
    </>
  )
}
```

---

## Testing Considerations

### useLocalStorage
- Mock `window.localStorage` in tests
- Test quota exceeded behavior
- Test storage event synchronization

### useDebounce
- Use `jest.useFakeTimers()` to control timing
- Test immediate update on mount
- Test debounce delay accuracy

### useMediaQuery
- Mock `window.matchMedia` with custom implementations
- Test SSR safety (returns false on server)
- Test event listener cleanup

### useSearch
- Test empty query returns all todos
- Test case-insensitive matching
- Test debouncing with fake timers
- Test highlight function with various inputs

### useTheme
- Test system preference detection
- Test localStorage persistence
- Test DOM class toggling
- Test theme mode cycling

### useSidebar
- Test mobile viewport override
- Test localStorage persistence
- Test responsive behavior on resize
- Test keyboard interactions (Escape)

---

## Implementation Checklist

- [ ] Create `/lib/hooks/useLocalStorage.ts`
- [ ] Create `/lib/hooks/useDebounce.ts`
- [ ] Create `/lib/hooks/useMediaQuery.ts`
- [ ] Create `/lib/hooks/useSearch.ts`
- [ ] Create `/lib/hooks/useTheme.ts`
- [ ] Create `/lib/hooks/useSidebar.ts`
- [ ] Add TypeScript interfaces for all hook return types
- [ ] Write unit tests for all utility hooks
- [ ] Write integration tests for feature hooks
- [ ] Document edge cases and browser compatibility
