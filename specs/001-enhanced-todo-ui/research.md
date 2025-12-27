# Research: Enhanced Todo UI Technical Decisions

**Date**: 2025-12-26
**Purpose**: Resolve technical unknowns for animation, virtual scrolling, and search implementation

## Animation Strategy

### Decision: CSS-Only Animations with Tailwind

**Rationale**:
- **Bundle Size**: 0KB additional (uses existing Tailwind + native CSS)
- **Performance**: Native CSS animations run on GPU, guaranteed 60fps
- **Compatibility**: Works perfectly with Next.js App Router and Server Components
- **Simplicity**: No external library dependencies, easier maintenance
- **Sufficient Features**: CSS transitions + keyframes can handle all required animations:
  - Status section transitions (fade + slide)
  - Sidebar slide-in/out
  - Theme toggle (color transitions)
  - Task item entrance/exit
  - Search results filtering

**Alternatives Considered**:

1. **Framer Motion** (43KB gzipped)
   - ❌ Large bundle size (fails <50KB requirement)
   - ✅ Excellent spring physics and layout animations
   - ✅ Great TypeScript support
   - ⚠️ Requires all animated components to be Client Components
   - **Rejected**: Bundle size overhead not justified for relatively simple animations

2. **React Spring** (28KB gzipped)
   - ⚠️ Acceptable bundle size but still adds weight
   - ✅ Physics-based animations with excellent performance
   - ✅ Good TypeScript support
   - ❌ Steeper learning curve than CSS
   - ❌ Hook-based API can complicate Server Component usage
   - **Rejected**: CSS can achieve same results with 0KB and better simplicity

3. **React Transition Group** (9KB gzipped)
   - ✅ Small bundle size
   - ❌ Lower-level API, requires more code
   - ❌ Less performant than CSS animations
   - ⚠️ Primarily for mount/unmount transitions, not layout animations
   - **Rejected**: CSS Transitions cover same use cases more simply

**Implementation Notes**:

```css
/* Animation patterns to use in globals.css */

/* Slide in from left (sidebar) */
@keyframes slideInLeft {
  from { transform: translateX(-100%); opacity: 0; }
  to { transform: translateX(0); opacity: 1; }
}

/* Fade and scale (task entrance) */
@keyframes fadeInScale {
  from { transform: scale(0.95); opacity: 0; }
  to { transform: scale(1); opacity: 1; }
}

/* Slide between sections (status change) */
.task-transition {
  transition: all 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

/* Theme color transitions */
:root {
  --transition-colors: background-color 300ms, color 300ms, border-color 300ms;
}
```

Tailwind classes to leverage:
- `transition-all duration-300 ease-in-out`
- `animate-fadeIn`, `animate-slideIn` (custom in tailwind.config)
- `hover:scale-105` for interactive elements
- `dark:bg-gray-900` for theme-aware colors

## Virtual Scrolling Strategy

### Decision: Conditional Implementation (Threshold-Based)

**Rationale**:
- **Pragmatic Approach**: Only add complexity when needed
- **Threshold**: Enable virtual scrolling when task count > 100
- **Most Users**: Will have <100 tasks (no virtualization overhead)
- **Performance**: Native DOM rendering is fast enough for <100 items
- **Simplicity**: Avoids library integration complexity for 90% of use cases
- **Animation Compatible**: Virtual scrolling can conflict with CSS animations, avoided when unnecessary

**Alternatives Considered**:

1. **TanStack Virtual** (react-virtual) - 11KB gzipped
   - ✅ Modern API, excellent TypeScript support
   - ✅ Dynamic height support (variable task sizes)
   - ✅ Actively maintained (2024 releases)
   - ✅ Lightweight and performant
   - ⚠️ Requires wrapper components (VirtualItem pattern)
   - **Selected** as library IF threshold exceeded

2. **react-window** - 6KB gzipped
   - ✅ Smaller bundle than TanStack Virtual
   - ✅ Battle-tested, widely used
   - ❌ Less TypeScript support
   - ❌ Fixed height optimization (dynamic heights require workarounds)
   - ❌ Not actively maintained (last update 2021)
   - **Rejected**: TanStack Virtual is better for variable-height tasks

3. **react-virtuoso** - 22KB gzipped
   - ✅ Best dynamic height support
   - ✅ Excellent DX with zero config
   - ❌ Larger bundle size
   - ❌ Overkill for our use case
   - **Rejected**: Bundle size not justified

4. **Custom Intersection Observer** - 0KB
   - ✅ No dependencies
   - ❌ Complex to implement correctly
   - ❌ Edge cases with dynamic heights
   - ❌ Reinventing the wheel
   - **Rejected**: Not worth custom implementation

**Implementation Notes**:

```typescript
// Conditional rendering pattern
function TodoList({ todos }: { todos: Todo[] }) {
  const shouldVirtualize = todos.length > 100

  if (shouldVirtualize) {
    return <VirtualizedTodoList todos={todos} />
  }

  return <StandardTodoList todos={todos} />
}
```

Phase 1 MVP: Skip virtualization entirely (spec indicates 500 tasks supported, most users have <50)
Phase 2 Enhancement: Add TanStack Virtual if user feedback indicates need

## Search & Highlighting Strategy

### Decision: Native JavaScript String Methods + Custom Highlighting

**Rationale**:
- **Bundle Size**: 0KB (no external libraries)
- **Performance**: Native `.includes()` is extremely fast (O(n*m) but m is tiny)
- **Simplicity**: Easy to understand and maintain
- **Sufficient**: Case-insensitive partial matching meets requirements
- **Highlighting**: Simple regex replace with `<mark>` tags (React-safe)

**Alternatives Considered**:

1. **Fuse.js** (fuzzy search) - 18KB gzipped
   - ✅ Sophisticated fuzzy matching
   - ✅ Scoring and ranking
   - ❌ Overkill for todo app (users expect exact matches)
   - ❌ Adds bundle weight for minimal benefit
   - **Rejected**: Too sophisticated for use case

2. **FlexSearch** - 6KB gzipped
   - ✅ Extremely fast full-text search
   - ✅ Small bundle
   - ❌ Requires index building (adds complexity)
   - ❌ Fuzzy matching not needed
   - **Rejected**: Index overhead not needed for small datasets

3. **react-highlight-words** - 2KB gzipped
   - ✅ Handles highlighting edge cases
   - ✅ Small bundle
   - ⚠️ Adds dependency for simple task
   - **Rejected**: Custom implementation is trivial

**Implementation Notes**:

### Search Algorithm
```typescript
// Simple, fast, case-insensitive search
function filterTasksBySearch(tasks: Todo[], query: string): Todo[] {
  const lowerQuery = query.toLowerCase().trim()

  if (!lowerQuery) return tasks

  return tasks.filter(task =>
    task.title.toLowerCase().includes(lowerQuery) ||
    task.description.toLowerCase().includes(lowerQuery)
  )
}
```

### Debouncing
```typescript
// Custom hook for debounced search (no lodash needed)
function useDebounce<T>(value: T, delay: number = 300): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(value)

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay)
    return () => clearTimeout(timer)
  }, [value, delay])

  return debouncedValue
}
```

### Text Highlighting
```typescript
// Safe React highlighting without dangerouslySetInnerHTML
function highlightText(text: string, query: string): React.ReactNode {
  if (!query.trim()) return text

  const lowerText = text.toLowerCase()
  const lowerQuery = query.toLowerCase().trim()
  const parts: React.ReactNode[] = []
  let lastIndex = 0

  let index = lowerText.indexOf(lowerQuery)
  while (index !== -1) {
    // Text before match
    if (index > lastIndex) {
      parts.push(text.substring(lastIndex, index))
    }

    // Matched text (highlighted)
    parts.push(
      <mark key={index} className="bg-yellow-200 dark:bg-yellow-900">
        {text.substring(index, index + query.length)}
      </mark>
    )

    lastIndex = index + query.length
    index = lowerText.indexOf(lowerQuery, lastIndex)
  }

  // Remaining text
  if (lastIndex < text.length) {
    parts.push(text.substring(lastIndex))
  }

  return parts
}
```

## Theme Management Strategy

### Decision: CSS Custom Properties + localStorage + prefers-color-scheme

**Rationale**:
- **Native Solution**: Uses CSS variables for instant theme switching
- **System Integration**: Respects user's OS theme preference
- **Persistence**: localStorage for user explicit choice
- **Performance**: Theme changes via CSS variable updates (no re-render)
- **Accessibility**: Ensures proper contrast in both modes

**Implementation Notes**:

```typescript
// Theme hook with system preference detection
function useTheme() {
  const [theme, setTheme] = useLocalStorage<ThemeMode>('todo-theme', 'system')

  const systemTheme = useMediaQuery('(prefers-color-scheme: dark)') ? 'dark' : 'light'

  const effectiveTheme = theme === 'system' ? systemTheme : theme

  useEffect(() => {
    document.documentElement.classList.toggle('dark', effectiveTheme === 'dark')
  }, [effectiveTheme])

  return { theme, setTheme, effectiveTheme }
}
```

CSS Variables (globals.css):
```css
:root {
  --bg-primary: #ffffff;
  --bg-secondary: #f3f4f6;
  --text-primary: #111827;
  --text-secondary: #6b7280;
  --border-color: #e5e7eb;
  --accent-color: #3b82f6;
}

.dark {
  --bg-primary: #0a0a0a;
  --bg-secondary: #1f2937;
  --text-primary: #f9fafb;
  --text-secondary: #9ca3af;
  --border-color: #374151;
  --accent-color: #60a5fa;
}
```

## Sidebar State Management

### Decision: localStorage + CSS Transitions + Responsive Breakpoints

**Rationale**:
- **Persistence**: User's sidebar preference saved across sessions
- **Responsive**: Auto-close on mobile (<768px), toggle on desktop
- **Performance**: CSS transitions for smooth animation
- **Accessibility**: Keyboard controls (Escape to close)

**Implementation Notes**:

```typescript
function useSidebar() {
  const [isOpen, setIsOpen] = useLocalStorage('todo-sidebar', true)
  const isMobile = useMediaQuery('(max-width: 768px)')

  // Force close on mobile
  useEffect(() => {
    if (isMobile && isOpen) {
      setIsOpen(false)
    }
  }, [isMobile])

  return {
    isOpen: isMobile ? false : isOpen,
    toggle: () => setIsOpen(!isOpen),
    open: () => setIsOpen(true),
    close: () => setIsOpen(false)
  }
}
```

## Summary of Decisions

| **Aspect** | **Decision** | **Bundle Impact** | **Rationale** |
|------------|--------------|-------------------|---------------|
| **Animations** | CSS-only (Tailwind) | 0KB | Native performance, sufficient features |
| **Virtual Scrolling** | Conditional (>100 tasks) | 0KB base, 11KB if needed | Pragmatic, most users don't need it |
| **Search** | Native `.includes()` | 0KB | Fast enough, exact matches sufficient |
| **Highlighting** | Custom `<mark>` component | 0KB | Simple regex, React-safe |
| **Debouncing** | Custom hook | 0KB | Trivial implementation, no lodash |
| **Theme** | CSS vars + localStorage | 0KB | Native solution, instant updates |
| **Sidebar** | CSS transitions + state | 0KB | Simple toggle with persistence |

**Total Bundle Increase**: 0KB baseline (may add 11KB if virtual scrolling needed for power users)

**Performance Validation**:
- ✅ 60fps animations (CSS GPU acceleration)
- ✅ <300ms search response (debounced native search)
- ✅ <300ms theme toggle (CSS variable update)
- ✅ <100ms interactive feedback (hover, focus states)
- ✅ Lighthouse score >90 (minimal bundle increase)

**Next Steps**: Proceed to Phase 1 (data model and contracts) with these technical decisions locked in.
