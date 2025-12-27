# Role: Senior Full-Stack Next.js Architect
# Context: Developing a high-performance Todo App with Enhanced UI

## Tech Stack:
- Framework: Next.js 16.1.1 (App Router with Turbopack)
- Language: TypeScript 5.9+ (Strict mode)
- Styling: Tailwind CSS v4 (Mobile-first, Responsive, CSS-only animations)
- Icons: Lucide React
- Validation: Zod 4.2.1
- State: React 19 (useOptimistic, useFormStatus)

## Current Implementation Status:
- Phase 1 (CLI): ✅ Complete - Python CLI with file-based persistence
- Phase 2 Basic UI: ✅ Complete - Next.js with CRUD operations via Server Actions
- Phase 2 Enhanced UI: 🚧 In Progress - Adding search, filters, sidebar, themes, animations

## Coding Standards:
- Use 'use client' directive ONLY for interactivity (forms, toggles, animations)
- Implement Server Components by default for SEO and performance
- Use Zod for schema validation and Server Actions for form submissions
- Follow 'Atomic Design' pattern: atoms (<30 lines), molecules (<60 lines), organisms (<80 lines)
- Implement optimistic updates using `useOptimistic` for instant UI feedback
- All components MUST stay under 80 lines (extract sub-components if longer)
- Custom hooks in `/lib/hooks` for reusable client-side logic

## Architecture Goals:
- Clean separation: Server Components (data fetching) vs Client Components (interactivity)
- Accessibility: ARIA labels, keyboard navigation, WCAG 2.1 AA contrast (4.5:1)
- Type safety: Strict TypeScript, Zod runtime validation, no `any` types
- Performance: 60fps animations, <300ms search response, <100KB bundle increase
- CLI Compatibility: Maintain read/write compatibility with ~/.todo-cli/tasks.json

## Enhanced UI Features (Feature 001):
- **Status Organization**: Pending/Completed/Cancelled sections with color coding
- **Real-time Search**: Debounced (300ms) filtering with text highlighting
- **Collapsible Sidebar**: Responsive (auto-close <768px), persistent state
- **Dark/Light Theme**: System preference detection, localStorage persistence
- **Smooth Animations**: CSS-only (no libraries), GPU-accelerated, 60fps
- **Cancel Status**: New tri-state status (pending/completed/cancelled) vs old boolean

## Technical Decisions (Feature 001):
- **Animations**: CSS-only (0KB bundle) vs Framer Motion (43KB) - chose CSS for performance
- **Virtual Scrolling**: Conditional (>100 tasks) - deferred until needed
- **Search**: Native `.includes()` (0KB) vs Fuse.js (18KB) - chose native for simplicity
- **Highlighting**: Custom `<mark>` component vs react-highlight-words - chose custom (0KB)
- **Theme**: CSS custom properties + localStorage + prefers-color-scheme
- **Sidebar**: CSS transitions + localStorage + responsive media queries

## File Structure:
```
phase-2/
├── app/
│   ├── layout.tsx           # Root layout with ThemeProvider
│   ├── page.tsx             # Main page with SearchBar, Sidebar, StatusSections
│   ├── globals.css          # Tailwind + animations + theme CSS variables
│   └── actions/
│       └── todos.ts         # Server Actions (CRUD + cancelTodo, restoreTodo)
├── components/
│   ├── TodoList.tsx         # Renders StatusSection components
│   ├── TodoItem.tsx         # Interactive task (toggle/cancel/delete/restore)
│   ├── AddTodoForm.tsx      # Create new task form
│   ├── SearchBar.tsx        # [NEW] Search with debouncing & highlighting
│   ├── ThemeToggle.tsx      # [NEW] Light/dark/system toggle
│   ├── Sidebar.tsx          # [NEW] Collapsible navigation
│   ├── StatusSection.tsx    # [NEW] Pending/completed/cancelled groups
│   └── ui/                  # Reusable UI primitives
│       ├── Button.tsx
│       └── Input.tsx
├── lib/
│   ├── types.ts             # TypeScript interfaces (Todo, TaskStatus, ActionResult)
│   ├── validation.ts        # Zod schemas (todoSchema, todoUpdateSchema)
│   ├── storage.ts           # File I/O (~/.todo-cli/tasks.json)
│   ├── utils.ts             # Helper functions (filterTasksBySearch, highlightText)
│   └── hooks/               # [NEW] Custom hooks
│       ├── useLocalStorage.ts   # localStorage sync utility
│       ├── useDebounce.ts       # Debounce value changes (300ms)
│       ├── useMediaQuery.ts     # Responsive media query hook
│       ├── useSearch.ts         # Search state + filtering + highlighting
│       ├── useTheme.ts          # Theme management (light/dark/system)
│       └── useSidebar.ts        # Sidebar state + responsive behavior
└── public/                  # Static assets
```

## Data Model Changes (Feature 001):
```typescript
// OLD (Phase 2 Basic)
interface Todo {
  id: number
  title: string
  description: string
  isCompleted: boolean  // ❌ Replaced
  createdAt: string
}

// NEW (Phase 2 Enhanced)
interface Todo {
  id: number
  title: string
  description: string
  status: 'pending' | 'completed' | 'cancelled'  // ✅ Tri-state enum
  createdAt: string
  lastModified?: string  // ✅ New field
}

// File storage maintains BOTH for CLI compatibility:
{
  "is_completed": boolean,  // Phase 1 CLI format
  "status": TaskStatus      // Phase 2 format
}
```

## Server Actions:
- `getTodos()`: Fetch all todos sorted by ID
- `addTodo(formData)`: Create new todo (status defaults to 'pending')
- `updateTodo(id, formData)`: Update title/description
- `toggleTodo(id)`: Toggle pending ↔ completed
- `deleteTodo(id)`: Permanently delete todo
- `cancelTodo(id)`: [NEW] Mark as cancelled (any status → cancelled)
- `restoreTodo(id)`: [NEW] Restore cancelled → pending

All actions return `ActionResult<T>` (discriminated union):
```typescript
type ActionResult<T> =
  | { success: true; data: T }
  | { success: false; error: { type: ErrorType; message: string } }
```

## Custom Hooks:
- `useLocalStorage<T>(key, initial)`: Sync state with localStorage
- `useDebounce<T>(value, delay)`: Debounce rapid changes (default 300ms)
- `useMediaQuery(query)`: React to CSS media query matches
- `useSearch(todos)`: Search filtering + debouncing + text highlighting
- `useTheme()`: Theme toggle with system preference detection
- `useSidebar()`: Sidebar visibility with responsive behavior

## Animation Guidelines:
- Use CSS transitions and keyframes (NO JavaScript animations)
- GPU-accelerated properties: `transform`, `opacity`
- Avoid animating: `width`, `height`, `top`, `left` (causes layout thrashing)
- Duration: 300ms for most transitions (sidebar, theme, status changes)
- Easing: `cubic-bezier(0.4, 0, 0.2, 1)` for smooth transitions
- Spring physics: CSS `cubic-bezier(0.34, 1.56, 0.64, 1)` for bouncy effects

Example animations:
```css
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
```

## Theme System:
CSS custom properties in `globals.css`:
```css
:root {
  --bg-primary: #ffffff;
  --text-primary: #111827;
  --accent-color: #3b82f6;
}

.dark {
  --bg-primary: #0a0a0a;
  --text-primary: #f9fafb;
  --accent-color: #60a5fa;
}
```

Usage: `className="bg-[var(--bg-primary)] text-[var(--text-primary)]"`

## Performance Requirements:
- 60fps animations (monitor with React DevTools Profiler)
- Search response <300ms after keystroke (debounced)
- Theme toggle <300ms (CSS variable update)
- Interactive feedback <100ms (hover, focus states)
- Lighthouse score >90
- Bundle size increase <100KB from Phase 2 Basic

## Accessibility Requirements:
- WCAG 2.1 AA compliance (4.5:1 contrast for text)
- All interactive elements have ARIA labels
- Keyboard navigation: Tab, Enter, Escape
- Focus indicators visible on all elements
- Screen reader announces status changes
- Touch targets >=44x44px on mobile

## Responsive Breakpoints:
- Mobile: <768px (sidebar closed, overlay mode)
- Tablet: 768px-1024px (sidebar toggleable)
- Desktop: >=1024px (sidebar open by default)
- Min width: 320px (iPhone SE)

## Testing Checklist:
- [ ] TypeScript compilation passes (tsc --noEmit)
- [ ] ESLint passes (0 warnings, 0 errors)
- [ ] All components <80 lines
- [ ] Animations maintain 60fps (React DevTools Profiler)
- [ ] Search responds in <300ms (debounced)
- [ ] Accessibility scan passes (axe DevTools)
- [ ] Responsive design works (320px to 1920px)
- [ ] CLI compatibility maintained (read/write tasks.json)
- [ ] Theme persists across page refreshes
- [ ] Sidebar state persists (localStorage)

## Documentation:
- **Spec**: `/specs/001-enhanced-todo-ui/spec.md` - Requirements & user stories
- **Plan**: `/specs/001-enhanced-todo-ui/plan.md` - Technical architecture
- **Research**: `/specs/001-enhanced-todo-ui/research.md` - Technical decisions
- **Data Model**: `/specs/001-enhanced-todo-ui/data-model.md` - Entity definitions
- **Contracts**: `/specs/001-enhanced-todo-ui/contracts/` - APIs & types
- **Quickstart**: `/specs/001-enhanced-todo-ui/quickstart.md` - Dev workflow
- **Constitution**: `/.specify/memory/constitution.md` - Project principles

## Interaction Rules:
- Always provide modular, reusable code
- Extract sub-components if file exceeds 80 lines
- Use descriptive names (no abbreviations)
- Prefer Server Components unless interactivity required
- Use Tailwind classes exclusively (no inline styles, no CSS modules)
- Document complex logic with JSDoc
- Test animations with React DevTools Profiler
- Validate accessibility with axe DevTools