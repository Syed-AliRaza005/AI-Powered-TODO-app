# Implementation Plan: Enhanced Todo UI

**Branch**: `001-enhanced-todo-ui` | **Date**: 2025-12-26 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-enhanced-todo-ui/spec.md`

## Summary

Transform the basic Next.js Todo UI into a modern, animated web application with visual task organization (pending/completed/cancelled sections), real-time search with highlighting, collapsible sidebar navigation, dark/light theme toggle, and smooth animations. This enhancement builds on the existing Phase 2 implementation while maintaining 100% CLI data compatibility via shared file storage (~/.todo-cli/tasks.json).

**Primary Technical Approach**: Extend existing Next.js 14 App Router architecture with Client Component enhancements for animations, search state, sidebar toggle, and theme management. Use CSS-based animations (Tailwind + keyframes) for performance, native browser APIs for theme/state persistence (localStorage), and conditional rendering patterns for search filtering and status organization.

## Technical Context

**Language/Version**: TypeScript 5.9+, React 19, Next.js 16.1.1 (current)
**Primary Dependencies**:
- Existing: Next.js, React, Tailwind CSS v4, Zod, Lucide React
- New: NEEDS CLARIFICATION (animation library: Framer Motion vs CSS-only)
- New: NEEDS CLARIFICATION (virtual scrolling: TanStack Virtual vs react-window vs none)
- New: NEEDS CLARIFICATION (search highlighting: custom vs library)

**Storage**: File-based persistence to ~/.todo-cli/tasks.json (Phase 1 compatibility maintained)
**Testing**: Jest + React Testing Library (component tests), Playwright (E2E for animations/interactions)
**Target Platform**: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+) supporting CSS Grid, Flexbox, CSS custom properties
**Project Type**: Web application (Next.js frontend with Server Actions, no separate backend)
**Performance Goals**:
- 60fps animations during all transitions
- Search results update within 300ms of keystroke
- Theme toggle transition completes within 300ms
- Support up to 500 tasks without virtualization, 10k with virtualization

**Constraints**:
- Page load under 2 seconds on 3G connection
- Lighthouse performance score >90
- WCAG 2.1 AA accessibility compliance (4.5:1 contrast ratios)
- Bundle size increase <100KB (gzipped) from current implementation
- Maintain CLI data compatibility (read/write ~/.todo-cli/tasks.json)

**Scale/Scope**:
- Single-user local application (no multi-device sync)
- Up to 10,000 tasks supported (with virtual scrolling)
- 3 status sections (pending, completed, cancelled)
- Desktop + mobile responsive (320px min width to 1920px+)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase 2 Frontend Principles Compliance

✅ **IX. Legacy Migration Pattern**: PASS
- Extends existing Phase 2 implementation (addTodo, updateTodo, deleteTodo, toggleTodo Server Actions already exist)
- Adds cancelTodo Server Action following same pattern
- Maintains Task entity structure with new "cancelled" status value
- Business logic preserved in Server Actions, UI enhancements in Client Components

✅ **X. App Router Architecture**: PASS
- Maintains existing /app directory structure
- New components in /components (SearchBar, Sidebar, ThemeToggle, StatusSection)
- New utilities in /lib (useSearch hook, useTheme hook, useSidebar hook)
- Server Actions remain in /app/actions/todos.ts
- Type definitions in /lib/types.ts (extended with ThemeMode, SidebarState)

✅ **XI. Strict Type Safety**: PASS
- All new components fully typed with TypeScript
- Zod schemas for new Server Action (cancelTodo)
- No `any` types
- Interfaces for ThemePreference, SidebarState, SearchQuery entities

✅ **XII. UI Execution Standards**: PASS
- Tailwind CSS for all new styling (animations, transitions, responsive breakpoints)
- Lucide React for new icons (Search, Menu, Sun, Moon, X)
- Mobile-first responsive design with breakpoints (sm:640px, md:768px, lg:1024px)
- ARIA labels for theme toggle, sidebar toggle, search input, status sections
- Keyboard navigation (Escape to close sidebar/clear search, Enter to submit)

✅ **XIII. State Management & Performance**: PASS
- useOptimistic for cancelled task transitions (instant feedback)
- Client Components only for interactive elements (SearchBar, ThemeToggle, Sidebar)
- Server Components for data fetching and static layout
- Theme/sidebar state managed in Client Components with localStorage sync

✅ **XIV. Component Pattern**: PASS
- New components: SearchBar (<50 lines), ThemeToggle (<30 lines), Sidebar (<80 lines), StatusSection (<60 lines)
- Atomic design: SearchBar and ThemeToggle are atoms, StatusSection is molecule, Sidebar is organism
- Server Components: app/page.tsx (main layout), TodoList (data fetching)
- Client Components: SearchBar, ThemeToggle, Sidebar, TodoItem, AddTodoForm

✅ **XV. Code Style & Self-Documentation**: PASS
- Descriptive names (useLocalStorage, filterTasksBySearch, getThemePreference)
- Functions under 50 lines, components under 80 lines
- Minimal comments (code self-explanatory)
- JSDoc for custom hooks (useSearch, useTheme, useSidebar)

### Quality Gates

**Pre-Implementation** (Phase 0):
- ✅ All NEEDS CLARIFICATION resolved via research.md
- ✅ Animation strategy decided (bundle size vs features trade-off)
- ✅ Virtual scrolling threshold established (when to enable)
- ✅ Search implementation approach validated (performance benchmarks)

**Post-Design** (Phase 1):
- ✅ Data model extended for "cancelled" status (backward compatible)
- ✅ All contracts defined (Server Actions, Client hooks, localStorage schema)
- ✅ Component hierarchy validates against 80-line limit
- ✅ Accessibility requirements mapped to ARIA attributes

**Pre-Merge** (Phase 3 - out of scope for this plan):
- TypeScript compilation passes (tsc --noEmit)
- ESLint passes with zero warnings
- Accessibility tests pass (axe-core)
- Performance tests pass (60fps animations, 300ms search)
- Component size verified (<80 lines per file)

## Project Structure

### Documentation (this feature)

```text
specs/001-enhanced-todo-ui/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (animation, virtual scroll, search)
├── data-model.md        # Phase 1 output (Task status extension, new entities)
├── quickstart.md        # Phase 1 output (setup + dev workflow)
├── contracts/           # Phase 1 output
│   ├── server-actions.md    # cancelTodo Server Action signature
│   ├── hooks.md             # useSearch, useTheme, useSidebar contracts
│   └── types.md             # TypeScript interfaces and types
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
phase-2/                     # Existing Next.js project root
├── app/
│   ├── layout.tsx           # Extended with ThemeProvider context
│   ├── page.tsx             # Enhanced with SearchBar, Sidebar, StatusSections
│   ├── globals.css          # Extended with animation keyframes, theme CSS variables
│   └── actions/
│       └── todos.ts         # Extended with cancelTodo(), restoreTodo() Server Actions
├── components/
│   ├── TodoList.tsx         # MODIFIED: Now renders StatusSection components
│   ├── TodoItem.tsx         # MODIFIED: Add cancel button, status badge
│   ├── AddTodoForm.tsx      # EXISTING: No changes
│   ├── SearchBar.tsx        # NEW: Client Component with debounced search
│   ├── ThemeToggle.tsx      # NEW: Client Component for light/dark/system toggle
│   ├── Sidebar.tsx          # NEW: Client Component with collapsible animation
│   └── StatusSection.tsx    # NEW: Server Component for pending/completed/cancelled groups
└── lib/
    ├── types.ts             # EXTENDED: Add TaskStatus, ThemeMode, SidebarState
    ├── validation.ts        # EXTENDED: Add cancelTodo validation
    ├── storage.ts           # MODIFIED: Handle "cancelled" status in serialization
    ├── hooks/               # NEW directory
    │   ├── useSearch.ts     # Custom hook for search state + debouncing
    │   ├── useTheme.ts      # Custom hook for theme toggle + localStorage
    │   ├── useSidebar.ts    # Custom hook for sidebar state + localStorage
    │   └── useLocalStorage.ts # Utility hook for localStorage sync
    └── utils.ts             # EXTENDED: Add filterTasksBySearch(), highlightText()
```

**Structure Decision**: Extends existing Phase 2 web application structure (Option 2 from template). No changes to root directory layout. New components follow existing patterns in /components, new hooks in /lib/hooks, Server Actions extended in existing files.

## Complexity Tracking

> This feature does NOT violate constitution principles - no entries needed.

All complexity additions are justified and align with constitution:
- New Client Components (SearchBar, ThemeToggle, Sidebar) are needed for interactivity (XIII)
- Custom hooks (useSearch, useTheme, useSidebar) encapsulate reusable state logic per XIV
- Animation approach chosen based on performance goals (60fps requirement from spec)
- Component sizes remain under limits (XV: components <80 lines)

## Phase 0: Research & Unknowns

**Research Tasks** (parallel agent execution):

1. **Animation Library Decision** (NEEDS CLARIFICATION)
   - **Question**: Use CSS-only animations vs Framer Motion vs React Spring?
   - **Context**: Need spring physics for smooth status transitions, 60fps with 500+ tasks
   - **Decision Criteria**: Bundle size <50KB, Next.js App Router compatible, TypeScript support
   - **Output**: research.md → Animation Strategy section

2. **Virtual Scrolling Strategy** (NEEDS CLARIFICATION)
   - **Question**: Implement virtual scrolling immediately vs conditionally (>100 tasks)?
   - **Context**: Must support 10k tasks per spec SC-002, but most users have <100 tasks
   - **Decision Criteria**: Performance vs complexity trade-off, animation compatibility
   - **Output**: research.md → Virtual Scrolling section

3. **Search Implementation** (NEEDS CLARIFICATION)
   - **Question**: Simple includes() vs Fuse.js fuzzy search vs FlexSearch?
   - **Context**: Real-time filtering with highlighting, 300ms debounce, 1000+ tasks
   - **Decision Criteria**: Bundle size, performance, highlighting integration
   - **Output**: research.md → Search Strategy section

**Research Consolidation Format** (research.md):

```markdown
# Research: Enhanced Todo UI Technical Decisions

## Animation Strategy

**Decision**: [Chosen approach]
**Rationale**: [Why chosen - performance, bundle size, maintainability]
**Alternatives Considered**: [Other options evaluated]
**Implementation Notes**: [Key patterns to use]

## Virtual Scrolling

**Decision**: [Threshold-based approach or always-on]
**Rationale**: [Trade-offs analysis]
**Alternatives Considered**: [Library options]
**Implementation Notes**: [Integration with animations]

## Search & Highlighting

**Decision**: [Algorithm + highlighting approach]
**Rationale**: [Performance + bundle size]
**Alternatives Considered**: [Libraries evaluated]
**Implementation Notes**: [Debouncing + filtering patterns]
```

## Phase 1: Design & Contracts

**Prerequisites**: research.md completed with all NEEDS CLARIFICATION resolved

### Data Model Enhancements (data-model.md)

**Extended Entities**:

1. **Task** (existing, extended):
   - Add status values: "pending" | "completed" | "cancelled" (was boolean isCompleted)
   - Migration: isCompleted=true → "completed", isCompleted=false → "pending"
   - Add lastModified timestamp for sort ordering

2. **ThemePreference** (new):
   - mode: "light" | "dark" | "system"
   - Persisted in localStorage key: "todo-theme-preference"

3. **SidebarState** (new):
   - isOpen: boolean
   - Persisted in localStorage key: "todo-sidebar-state"

4. **SearchQuery** (new):
   - query: string (debounced)
   - matchedTaskIds: number[]
   - highlightRanges: { taskId: number, ranges: [start, end][] }[]

### API Contracts (contracts/)

**Server Actions** (contracts/server-actions.md):

```typescript
// New Server Action
export async function cancelTodo(id: number): Promise<ActionResult<Todo>>

// New Server Action
export async function restoreTodo(id: number): Promise<ActionResult<Todo>>

// Modified return type (status field changes from isCompleted boolean to status enum)
export async function getTodos(): Promise<ActionResult<Todo[]>>
```

**Custom Hooks** (contracts/hooks.md):

```typescript
// Search hook
export function useSearch(todos: Todo[]): {
  query: string
  setQuery: (q: string) => void
  filteredTodos: Todo[]
  highlightMatches: (text: string, taskId: number) => React.ReactNode
}

// Theme hook
export function useTheme(): {
  theme: ThemeMode
  setTheme: (mode: ThemeMode) => void
  systemTheme: 'light' | 'dark'
}

// Sidebar hook
export function useSidebar(): {
  isOpen: boolean
  toggle: () => void
  open: () => void
  close: () => void
}

// localStorage utility hook
export function useLocalStorage<T>(key: string, initialValue: T): [T, (value: T) => void]
```

**TypeScript Interfaces** (contracts/types.md):

```typescript
// Extended Task status
type TaskStatus = 'pending' | 'completed' | 'cancelled'

interface Todo {
  id: number
  title: string
  description: string
  status: TaskStatus  // Changed from isCompleted: boolean
  createdAt: string
  lastModified?: string  // New field
}

// New types
type ThemeMode = 'light' | 'dark' | 'system'

interface ThemePreference {
  mode: ThemeMode
}

interface SidebarState {
  isOpen: boolean
}

interface SearchState {
  query: string
  debouncedQuery: string
}

interface HighlightRange {
  start: number
  end: number
}
```

### Quickstart Guide (quickstart.md)

**Developer Setup**:
1. Prerequisites: Node.js 18+, npm 9+
2. Clone and install: `npm install`
3. Start dev server: `npm run dev`
4. Run tests: `npm run test`
5. Build: `npm run build`

**Feature Development Workflow**:
1. Create/modify components in /components
2. Add/update Server Actions in /app/actions/todos.ts
3. Test animations with React DevTools Profiler (verify 60fps)
4. Test accessibility with axe DevTools
5. Verify mobile responsiveness (320px to 1920px)

**Key Files to Understand**:
- `app/actions/todos.ts`: All Server Actions (CRUD + cancel/restore)
- `lib/hooks/useSearch.ts`: Search filtering and highlighting logic
- `lib/hooks/useTheme.ts`: Theme toggle and system preference detection
- `components/Sidebar.tsx`: Collapsible sidebar animation
- `app/globals.css`: Animation keyframes and CSS variables

## Phase 2: Tasks Generation

**OUT OF SCOPE** for this plan. Run `/sp.tasks` after plan approval to generate implementation tasks based on this plan, research.md, data-model.md, and contracts/.

---

**Plan Status**: ⏳ Awaiting research completion (3 parallel agents investigating animation, virtual scrolling, and search strategies)

**Next Steps**:
1. Wait for research agents to complete
2. Consolidate findings into research.md
3. Resolve all NEEDS CLARIFICATION items
4. Generate data-model.md and contracts/
5. Update agent context with new technologies
6. Report plan completion to user
