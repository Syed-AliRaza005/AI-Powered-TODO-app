# Research: Next.js Todo Web UI

**Feature**: 003-nextjs-todo-ui
**Date**: 2025-12-25
**Phase**: 0 - Technology Research & Decisions

## Executive Summary

This document captures all technology decisions and research findings for implementing a Next.js 14 web UI that migrates the Phase 1 Python CLI Todo application to a modern, accessible web interface. All decisions align with Constitution v2.0.0 Phase 2 Frontend Architecture principles.

## Technology Stack Decisions

### 1. Frontend Framework

**Decision**: Next.js 14 with App Router

**Rationale**:
- **Constitution Principle X (App Router Architecture)**: Mandates Next.js 14 App Router for better performance, automatic code splitting, and Server Components
- **Server Components by default**: Reduces JavaScript bundle size, improves initial page load performance (SC-001: <2 seconds)
- **Server Actions**: Built-in pattern for form submissions and data mutations without separate API layer
- **File-system routing**: Simplifies routing logic with intuitive file structure in `app/` directory
- **React 19 support**: Enables use of `useOptimistic` and `useFormStatus` hooks for instant UX (Constitution Principle XIII)

**Alternatives Considered**:
- **Create React App**: Rejected - outdated, no SSR, no built-in Server Components, poor performance
- **Vite + React**: Rejected - requires custom SSR setup, no Server Actions pattern, more configuration
- **Remix**: Rejected - less established ecosystem, Constitution explicitly mandates Next.js 14

**Best Practices**:
- Use Server Components as default (no 'use client' unless necessary)
- Colocate Server Actions with pages or centralize in `app/actions/`
- Leverage automatic code splitting for optimal bundle sizes
- Use `loading.tsx` and `error.tsx` for route-level loading/error states

### 2. Styling Solution

**Decision**: Tailwind CSS 3.x with JIT compiler

**Rationale**:
- **Constitution Principle XII (UI Execution Standards)**: Mandates Tailwind CSS for all styling (no inline CSS, no CSS modules)
- **Utility-first approach**: Enables rapid UI development with consistent design system
- **Mobile-first responsive**: Built-in breakpoints (sm, md, lg, xl) align with FR-011 requirement (320px+ support)
- **Dark mode support**: Built-in dark: variant for Constitution requirement
- **Performance**: JIT compiler generates minimal CSS, purges unused styles automatically
- **Developer experience**: IntelliSense support, no context switching between files

**Alternatives Considered**:
- **CSS Modules**: Rejected - Constitution explicitly forbids CSS modules
- **Styled Components**: Rejected - runtime performance overhead, Constitution mandates Tailwind
- **Vanilla CSS**: Rejected - inconsistent patterns, no design system, hard to maintain

**Best Practices**:
- Define custom color palette in `tailwind.config.ts` for Glassmorphism theme
- Use Tailwind's dark: variant for dark mode
- Extract repeated patterns into components, not @apply directives (avoid CSS abstraction)
- Use Tailwind's built-in focus-visible for keyboard navigation (FR-012)

### 3. Icon Library

**Decision**: lucide-react

**Rationale**:
- **Constitution Principle XII**: Mandates lucide-react for all icons (no other icon libraries)
- **Tree-shakeable**: Only imports used icons, reduces bundle size
- **Consistent design**: Professional, modern icon set with uniform style
- **Accessibility**: Icons properly named for screen readers
- **TypeScript support**: Full type definitions included

**Alternatives Considered**:
- **React Icons**: Rejected - Constitution explicitly mandates lucide-react only
- **Heroicons**: Rejected - Constitution mandates lucide-react
- **Font Awesome**: Rejected - larger bundle size, Constitution mandates lucide-react

**Icons Needed**:
- `Plus` - Add new task button
- `Check`, `X` - Task completion indicators
- `Trash2` - Delete task button
- `Edit3` or `Pencil` - Edit task button
- `Circle` - Incomplete task indicator

### 4. Form Validation

**Decision**: Zod v3.x for runtime validation

**Rationale**:
- **Constitution Principle XI (Strict Type Safety)**: Mandates Zod for runtime validation of form inputs
- **Type inference**: Automatically generates TypeScript types from schemas
- **Compose-able**: Can build complex validation rules from simple primitives
- **Error messages**: Custom, user-friendly error messages (FR-003, FR-009)
- **Server Action integration**: Works seamlessly with Next.js Server Actions

**Validation Rules** (from Phase 1 repository.py):
```typescript
// Derived from repository._validate_title()
const todoSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(val => val.length > 0, "Task title cannot be empty or whitespace-only"),
  description: z.string().optional().default("")
});
```

**Alternatives Considered**:
- **React Hook Form + Yup**: Rejected - Constitution mandates Zod specifically
- **Native HTML validation**: Rejected - insufficient for complex rules, poor error UX
- **Manual validation**: Rejected - error-prone, no type inference

### 5. TypeScript Configuration

**Decision**: TypeScript 5.x with strict mode enabled

**Rationale**:
- **Constitution Principle XI**: Mandates strict mode in tsconfig.json, no `any` types
- **Compile-time safety**: Catches errors before runtime
- **IDE support**: Better autocomplete, refactoring, inline documentation
- **Type inference**: Zod schemas automatically generate types

**tsconfig.json Settings**:
```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "strictFunctionTypes": true
  }
}
```

**Alternatives Considered**:
- **JavaScript**: Rejected - Constitution requires TypeScript
- **TypeScript with loose mode**: Rejected - Constitution mandates strict mode

### 6. State Management

**Decision**: React 19 built-in hooks (useOptimistic, useFormStatus) + Server State

**Rationale**:
- **Constitution Principle XIII (State Management & Performance)**: Mandates useOptimistic for instant feedback, useFormStatus for loading states
- **Optimistic updates**: Instant UI feedback (SC-003: <100ms) before server confirmation (FR-008)
- **Server Components**: Fetch data on server, no client-side state management library needed
- **Minimal client JavaScript**: Server State reduces bundle size

**Patterns**:
```typescript
// Optimistic toggle (TodoItem.tsx - Client Component)
const [optimisticTodo, setOptimisticTodo] = useOptimistic(todo);

const handleToggle = async () => {
  setOptimisticTodo({ ...todo, isCompleted: !todo.isCompleted });
  await toggleTodo(todo.id);
};

// Form submission (AddTodoForm.tsx - Client Component)
const { pending } = useFormStatus();
```

**Alternatives Considered**:
- **Redux Toolkit**: Rejected - overkill for simple CRUD, increases bundle size unnecessarily
- **Zustand**: Rejected - Constitution mandates React 19 features, not external libraries
- **React Context**: Rejected - Constitution mandates useOptimistic pattern

### 7. Data Storage Integration

**Decision**: Read/write to ~/.todo-cli/tasks.json (Phase 1 CLI storage)

**Rationale**:
- **Data compatibility**: FR-005, SC-009 require 100% compatibility with Phase 1 CLI
- **Same file format**: JSON structure from repository.py (next_id, tasks array)
- **Shared data model**: Task entity structure identical (id, title, description, is_completed, created_at)
- **Constitution Principle IX (Legacy Migration)**: Must preserve business logic semantics

**File Format** (from repository.py:_save_to_file):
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
    }
  ]
}
```

**Implementation Approach**:
- Server Actions read/write JSON file using Node.js fs module
- Atomic writes (temp file + rename) to prevent corruption (from repository.py pattern)
- Error handling for corrupted/missing files (backup + fresh start pattern)

**Alternatives Considered**:
- **Separate database (SQLite/Postgres)**: Rejected - breaks Phase 1 CLI compatibility (SC-009)
- **API layer to Python backend**: Rejected - unnecessary complexity, file access sufficient
- **In-memory only**: Rejected - FR-005 requires persistence

### 8. Component Structure

**Decision**: Server Components with selective Client Components

**Rationale**:
- **Constitution Principle XIV (Component Pattern)**: Mandates specific component split:
  - TodoList (Server Component) - fetches data
  - TodoItem (Client Component) - interactive toggle/delete
  - AddTodoForm (Client Component) - form with Server Action
- **Performance**: Server Components reduce JavaScript bundle, faster initial load (SC-001)
- **Component size limit**: <80 lines per component (Constitution Principle XV)

**Component Hierarchy**:
```
app/page.tsx (Server Component)
└── TodoList (Server Component - fetches data)
    └── TodoItem (Client Component - 'use client')
        ├── Toggle Button (with useOptimistic)
        ├── Delete Button (with optimistic removal)
        └── Edit Button (inline edit or modal)

components/AddTodoForm.tsx (Client Component - 'use client')
└── Form with useFormStatus
```

**Alternatives Considered**:
- **All Client Components**: Rejected - increases bundle size, slower initial load
- **All Server Components**: Rejected - can't use interactivity (forms, optimistic updates)

### 9. Accessibility Implementation

**Decision**: WCAG 2.1 Level AA compliance with semantic HTML + ARIA

**Rationale**:
- **Requirements**: FR-012 (keyboard navigation), FR-013 (ARIA labels), SC-006 (accessibility compliance)
- **Assumptions**: Application must follow WCAG 2.1 Level AA guidelines
- **Semantic HTML**: Use native `<button>`, `<form>`, `<input>` for built-in accessibility
- **ARIA labels**: Supplement where visual context insufficient

**Implementation Checklist**:
- [ ] All interactive elements keyboard accessible (Tab, Enter, Space)
- [ ] Visible focus indicators (Tailwind's focus-visible)
- [ ] ARIA labels for icon buttons ("Add task", "Delete task #1", "Mark task #1 complete")
- [ ] Form error messages linked to inputs (aria-describedby)
- [ ] Loading states announced to screen readers (aria-live="polite")
- [ ] Semantic headings hierarchy (h1 for page title, etc.)

**Best Practices**:
- Use Tailwind's `focus-visible:ring-2` for keyboard focus indicators
- Test with keyboard only (no mouse)
- Test with screen reader (NVDA on Windows, VoiceOver on macOS)

### 10. Performance Optimization

**Decision**: Server Components + Code Splitting + Optimistic Updates

**Rationale**:
- **SC-001**: Load time <2 seconds - Server Components reduce initial JavaScript
- **SC-003**: Toggle feedback <100ms - useOptimistic provides instant UI update
- **SC-007**: Handle 1000+ tasks - Virtual scrolling if needed, pagination as fallback

**Optimization Strategies**:
1. **Server Components**: Default to server-side rendering, minimal client JS
2. **Code splitting**: Next.js automatic per-route splitting
3. **Lazy loading**: Dynamic imports for heavy components (modals, dialogs)
4. **Image optimization**: Use Next.js `<Image>` component (not applicable for this app)
5. **Bundle analysis**: Monitor with @next/bundle-analyzer

**Performance Budget** (implied from success criteria):
- Initial page load (FCP): <1 second
- Time to Interactive (TTI): <2 seconds (SC-001)
- JavaScript bundle: <100 KB (target for simple CRUD app)
- Toggle interaction: <100ms (SC-003)

**Alternatives Considered**:
- **Client-side rendering only**: Rejected - slower initial load, poor SEO
- **Full SSR without Server Components**: Rejected - larger bundle, Constitution mandates App Router

## Migration Mapping (Constitution Principle IX)

### Phase 1 CLI → Phase 2 Web UI

| Phase 1 (Python) | Phase 2 (Next.js) | Notes |
|------------------|-------------------|-------|
| `repository.add()` | Server Action `addTodo()` | Validation: title.strip(), non-empty check |
| `repository.get_all()` | Server Component data fetch | Sort by ID, return Task[] |
| `repository.get_by_id()` | Server Action helper | Error: TaskNotFoundError |
| `repository.update()` | Server Action `updateTodo()` | Validation: same as add() |
| `repository.delete()` | Server Action `deleteTodo()` | Confirmation in UI before calling |
| `repository.toggle_completion()` | Server Action `toggleTodo()` | Optimistic UI update first |
| `ValidationError` | Zod validation error | Display in form error state |
| `TaskNotFoundError` | Server Action error | Revert optimistic update, show toast |

### Data Model Compatibility

**Phase 1 (Python dataclass)**:
```python
@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    is_completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

**Phase 2 (TypeScript interface)**:
```typescript
interface Todo {
  id: number;
  title: string;
  description: string;
  isCompleted: boolean;  // camelCase for JS conventions
  createdAt: string;     // ISO string for JSON serialization
}
```

**Serialization**:
- Python: `datetime.isoformat()` → `"2025-12-25T10:30:00.123456"`
- TypeScript: Parse with `new Date(createdAt)` for display formatting

## Risk Analysis

### Risk 1: File System Access from Next.js

**Description**: Next.js Server Actions must read/write to ~/.todo-cli/tasks.json

**Mitigation**:
- Server Actions run on Node.js server with full filesystem access
- Use Node.js `fs` module (`fs.readFileSync`, `fs.writeFileSync`)
- Expand `~` to `process.env.HOME` or `os.homedir()` in Node.js
- Test file permissions on different operating systems

### Risk 2: Concurrent Access to JSON File

**Description**: Multiple browser tabs or CLI + web UI could corrupt JSON file

**Mitigation**:
- Use atomic writes (temp file + rename) from Phase 1 pattern
- Accept eventual consistency (last write wins) - documented in spec edge cases
- Consider file locking (node-file-lock) if testing reveals issues
- Out of scope for this phase: real-time sync across tabs (edge case documented)

### Risk 3: React 19 useOptimistic Browser Support

**Description**: React 19 features may not work in older browsers

**Mitigation**:
- Target modern browsers only (Chrome, Firefox, Safari, Edge - from assumptions)
- Next.js 14 automatically polyfills React features where possible
- Graceful degradation: forms work without JavaScript (progressive enhancement)
- Document minimum browser versions in quickstart.md

### Risk 4: Bundle Size with Optimistic Updates

**Description**: Client Components for optimistic updates increase JavaScript bundle

**Mitigation**:
- Keep Client Components small (<80 lines - Constitution Principle XV)
- Use Server Components for everything except interactive elements
- Monitor bundle with @next/bundle-analyzer
- Target <100 KB total JavaScript (reasonable for simple CRUD app)

### Risk 5: Accessibility Compliance Verification

**Description**: Manual testing required to verify WCAG 2.1 AA compliance

**Mitigation**:
- Use automated tools (axe-core, Lighthouse) for baseline checks
- Manual keyboard-only testing for every user story
- Manual screen reader testing (NVDA/VoiceOver) for critical flows
- Document accessibility testing procedure in quickstart.md

## Decision Log

| Decision | Date | Rationale | Alternatives |
|----------|------|-----------|--------------|
| Next.js 14 App Router | 2025-12-25 | Constitution mandate, Server Components | Vite, CRA, Remix |
| Tailwind CSS | 2025-12-25 | Constitution mandate, utility-first | Styled Components, CSS Modules |
| lucide-react | 2025-12-25 | Constitution mandate, tree-shakeable | React Icons, Heroicons |
| Zod validation | 2025-12-25 | Constitution mandate, type inference | Yup, manual validation |
| useOptimistic pattern | 2025-12-25 | Constitution mandate, instant UX | Redux, Context API |
| TypeScript strict mode | 2025-12-25 | Constitution mandate, compile-time safety | Loose mode, JavaScript |
| JSON file storage | 2025-12-25 | Phase 1 compatibility requirement | Database, API layer |
| WCAG 2.1 AA | 2025-12-25 | Spec assumptions, best practices | WCAG 2.0, no accessibility |

## Next Steps

1. Create `data-model.md` defining TypeScript interfaces from Phase 1 models
2. Generate API contracts (Server Actions signatures) in `/contracts/`
3. Create `quickstart.md` with setup, development, and testing instructions
4. Fill `plan.md` template with all decisions and structure
5. Proceed to `/sp.tasks` to generate implementation tasks
