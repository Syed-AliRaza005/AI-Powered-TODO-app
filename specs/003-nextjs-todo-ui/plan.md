# Implementation Plan: Next.js Todo Web UI

**Branch**: `003-nextjs-todo-ui` | **Date**: 2025-12-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-nextjs-todo-ui/spec.md`

## Summary

Transform the Phase 1 Python CLI Todo application into a modern, accessible Next.js 14 web interface. The web UI will provide instant user feedback through optimistic updates, maintain 100% data compatibility with the CLI application by sharing the same JSON storage file (~/.todo-cli/tasks.json), and deliver a responsive, keyboard-accessible interface that works seamlessly across mobile, tablet, and desktop devices.

**Technical Approach**: Leverage Next.js 14 App Router with Server Components for optimal performance, implement Server Actions for CRUD operations without a separate API layer, use React 19's useOptimistic hook for instant UI feedback (<100ms), and apply Tailwind CSS with a Glassmorphism theme for modern aesthetics. The implementation follows Constitution v2.0.0 Phase 2 Frontend Architecture principles, systematically migrating business logic from Python repository methods to TypeScript Server Actions while preserving validation rules and error handling patterns.

## Technical Context

**Language/Version**: TypeScript 5.x (strict mode enabled)
**Framework**: Next.js 14.x (App Router, Server Components, Server Actions)
**Primary Dependencies**:
- React 19 (useOptimistic, useFormStatus hooks)
- Tailwind CSS 3.x (utility-first styling, JIT compiler)
- Zod 3.x (runtime validation, type inference)
- lucide-react (tree-shakeable icons)
- Node.js fs module (file I/O for ~/.todo-cli/tasks.json)

**Storage**: JSON file at ~/.todo-cli/tasks.json (shared with Phase 1 CLI)
**Testing**: Jest + React Testing Library (unit tests), axe-core (accessibility), manual keyboard/screen reader testing
**Target Platform**: Modern web browsers (Chrome, Firefox, Safari, Edge) on desktop, tablet, and mobile (320px+ width)
**Project Type**: Web application (Next.js App Router)

**Performance Goals**:
- Initial page load (Time to Interactive): <2 seconds (SC-001)
- Toggle interaction feedback: <100 milliseconds (SC-003 - optimistic updates)
- Form validation response: <200 milliseconds (SC-008)
- Smooth scrolling with 1000+ tasks (SC-007)
- JavaScript bundle size: <100 KB (target for simple CRUD app)

**Constraints**:
- **Phase 1 compatibility**: MUST maintain 100% data compatibility with CLI (SC-009) - same JSON format, validation rules, error handling
- **Accessibility**: MUST meet WCAG 2.1 Level AA (FR-012, FR-013, SC-006) - keyboard navigation, ARIA labels, screen reader support
- **Responsive design**: MUST work on mobile devices ≥320px width (FR-011, SC-004)
- **Single-user**: No real-time multi-user collaboration or conflict resolution (documented as edge case)
- **Modern browsers**: Target Chrome, Firefox, Safari, Edge (no IE support)
- **Constitution compliance**: MUST follow Constitution v2.0.0 Phase 2 principles (Principles IX-XV)

**Scale/Scope**:
- Typical usage: 10-100 active tasks per user
- Performance tested: Up to 1000+ tasks without degradation (SC-007)
- Single-user application (no authentication/authorization)
- 5 user stories (P1-P5) with 15 functional requirements

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Constitution v2.0.0 - Phase 2 Frontend Principles

**✅ Principle IX - Legacy Migration Pattern (NON-NEGOTIABLE)**
- Status: PASS
- Evidence: Migration mapping documented in research.md
  - `repository.add()` → Server Action `addTodo()`
  - `repository.get_all()` → Server Component data fetch
  - `repository.toggle_completion()` → Server Action `toggleTodo()`
  - `repository.delete()` → Server Action `deleteTodo()`
  - `repository.update()` → Server Action `updateTodo()`
- Validation rules preserved: title.trim(), non-empty check from repository._validate_title()
- Error handling patterns maintained: ValidationError, TaskNotFoundError, StorageError

**✅ Principle X - App Router Architecture (NON-NEGOTIABLE)**
- Status: PASS
- Evidence: Directory structure defined in quickstart.md and research.md
  - Page layouts: `app/layout.tsx`, `app/page.tsx`
  - Reusable UI: `components/TodoList.tsx`, `components/TodoItem.tsx`, `components/AddTodoForm.tsx`
  - Business logic: `lib/storage.ts`, `lib/validation.ts`, `lib/types.ts`
  - Server Actions: `app/actions/todos.ts`

**✅ Principle XI - Strict Type Safety (NON-NEGOTIABLE)**
- Status: PASS
- Evidence: Type safety documented in data-model.md
  - TypeScript interfaces: `Todo`, `TodoFormData`, `TodoUpdateData`
  - Zod schemas: `todoSchema`, `todoUpdateSchema` with type inference
  - tsconfig.json: strict mode enabled, noImplicitAny, strictNullChecks
  - No `any` types policy enforced

**✅ Principle XII - UI Execution Standards**
- Status: PASS
- Evidence: Styling decisions in research.md and quickstart.md
  - Tailwind CSS for all styling (no CSS modules, no inline CSS)
  - Glassmorphism theme with dark mode support
  - lucide-react for all icons (Check, X, Trash2, Edit3, Plus, Circle)
  - Mobile-first responsive (breakpoints: sm, md, lg, xl)
  - ARIA labels and keyboard navigation (WCAG 2.1 AA)

**✅ Principle XIII - State Management & Performance**
- Status: PASS
- Evidence: Optimistic update patterns in contracts/server-actions.md
  - `useOptimistic` for toggle/delete instant feedback (SC-003: <100ms)
  - `useFormStatus` for form submission loading states (FR-014)
  - Server Components by default (`getTodos`, `TodoList`)
  - Client Components only for interactivity (`TodoItem`, `AddTodoForm`)

**✅ Principle XIV - Component Pattern (NON-NEGOTIABLE)**
- Status: PASS
- Evidence: Component structure in quickstart.md
  - TodoList (Server Component) - fetches data, no 'use client'
  - TodoItem (Client Component) - interactive with 'use client', useOptimistic
  - AddTodoForm (Client Component) - form with 'use client', useFormStatus
  - Component size limit: <80 lines enforced (Constitution Principle XV)

**✅ Principle XV - Code Style & Self-Documentation**
- Status: PASS
- Evidence: Coding standards in quickstart.md
  - Components <80 lines (extract sub-components if exceeding)
  - Functions <50 lines
  - Descriptive variable names (no abbreviations)
  - Minimal comments (code should be self-explanatory)
  - JSDoc for public APIs

### Quality Gates Summary

| Gate | Status | Notes |
|------|--------|-------|
| Legacy Migration Pattern | ✅ PASS | All repository methods mapped to Server Actions |
| App Router Architecture | ✅ PASS | Directory structure follows Principle X exactly |
| Strict Type Safety | ✅ PASS | TypeScript strict mode, Zod validation, no `any` |
| UI Execution Standards | ✅ PASS | Tailwind + lucide-react + accessibility enforced |
| State Management | ✅ PASS | useOptimistic + useFormStatus patterns defined |
| Component Pattern | ✅ PASS | Server/Client split per Constitution |
| Code Style | ✅ PASS | Component size limits, self-documenting code |

**Overall Assessment**: ✅ **ALL GATES PASSED** - Ready to proceed to implementation

## Project Structure

### Documentation (this feature)

```text
specs/003-nextjs-todo-ui/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (technology decisions)
├── data-model.md        # Phase 1 output (TypeScript interfaces)
├── quickstart.md        # Phase 1 output (developer guide)
├── contracts/           # Phase 1 output (API contracts)
│   └── server-actions.md
├── checklists/
│   └── requirements.md  # Spec quality validation
└── spec.md              # Feature requirements (input)
```

### Source Code (phase-2/)

```text
phase-2/
├── app/
│   ├── layout.tsx           # Root layout with Tailwind, dark mode support
│   ├── page.tsx             # Main todo page (Server Component)
│   ├── globals.css          # Tailwind @layer directives
│   ├── loading.tsx          # Loading state for Suspense
│   ├── error.tsx            # Error boundary for route errors
│   └── actions/
│       └── todos.ts         # Server Actions: getTodos, addTodo, toggleTodo, deleteTodo, updateTodo
│
├── components/
│   ├── TodoList.tsx         # Server Component - fetches todos, maps to TodoItem
│   ├── TodoItem.tsx         # Client Component - checkbox, delete, edit (useOptimistic)
│   ├── AddTodoForm.tsx      # Client Component - create form (useFormStatus)
│   ├── EmptyState.tsx       # Display when no todos exist
│   └── ui/
│       ├── Button.tsx       # Reusable button (variants: primary, secondary, danger)
│       ├── Input.tsx        # Reusable input with error states
│       ├── Dialog.tsx       # Confirmation dialog for delete
│       └── Toast.tsx        # Toast notifications for errors/success
│
├── lib/
│   ├── types.ts             # TypeScript interfaces: Todo, TodoFormData, TodoUpdateData, ActionResult
│   ├── validation.ts        # Zod schemas: todoSchema, todoUpdateSchema
│   ├── storage.ts           # File I/O: readStorage, writeStorage, getStoragePath
│   └── utils.ts             # Helper functions: formatDate, cn (classnames utility)
│
├── public/                  # Static assets (if any)
├── __tests__/
│   ├── actions/
│   │   └── todos.test.ts    # Unit tests for Server Actions
│   └── components/
│       ├── TodoItem.test.tsx
│       └── AddTodoForm.test.tsx
│
├── package.json
├── tsconfig.json            # TypeScript config (strict: true)
├── tailwind.config.ts       # Tailwind config (Glassmorphism theme, dark mode)
├── next.config.js           # Next.js config
├── postcss.config.js        # PostCSS config (Tailwind)
└── .eslintrc.json           # ESLint config
```

**Structure Decision**: Web application (Option 2) with frontend in phase-2/ directory. The source structure follows Next.js 14 App Router conventions with clear separation: `app/` for routing and Server Actions, `components/` for reusable UI, `lib/` for business logic and utilities. This structure optimizes for Server Components (default) with selective Client Components for interactivity, aligning with Constitution Principle X and XIV.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. All Constitution v2.0.0 Phase 2 principles (IX-XV) are satisfied without compromises. Project structure, technology choices, and component patterns align perfectly with constitutional requirements.

## Phase 0: Research & Technology Decisions

**Output**: `research.md` - All technology decisions documented with rationale

**Key Decisions**:

1. **Framework**: Next.js 14 with App Router
   - Rationale: Constitution mandate, Server Components reduce bundle size, Server Actions eliminate API layer
   - Alternatives rejected: Create React App (outdated), Vite + React (no SSR), Remix (Constitution mandates Next.js)

2. **Styling**: Tailwind CSS 3.x with JIT
   - Rationale: Constitution mandate, mobile-first responsive, utility-first rapid development
   - Theme: Glassmorphism with dark mode support (Constitution Principle XII)

3. **Icons**: lucide-react
   - Rationale: Constitution mandate, tree-shakeable, consistent design
   - Icons needed: Plus, Check, X, Trash2, Edit3/Pencil, Circle

4. **Validation**: Zod v3.x
   - Rationale: Constitution mandate, type inference, custom error messages
   - Schemas: `todoSchema` (create), `todoUpdateSchema` (edit)

5. **State Management**: React 19 hooks + Server State
   - `useOptimistic` for instant toggle/delete feedback (<100ms - SC-003)
   - `useFormStatus` for form loading states
   - Server Components fetch data (no client state library needed)

6. **Storage**: ~/.todo-cli/tasks.json (Phase 1 CLI storage)
   - Rationale: FR-005, SC-009 require 100% Phase 1 compatibility
   - Implementation: Node.js fs module, atomic writes (temp + rename)

7. **TypeScript**: v5.x with strict mode
   - tsconfig: strict, noImplicitAny, strictNullChecks, strictFunctionTypes
   - Rationale: Constitution Principle XI mandate

8. **Accessibility**: WCAG 2.1 Level AA
   - Semantic HTML, ARIA labels, keyboard navigation, focus indicators
   - Testing: axe-core (automated), manual keyboard/screen reader tests

**Migration Mapping** (Constitution Principle IX):

| Phase 1 (Python) | Phase 2 (Next.js) | Notes |
|------------------|-------------------|-------|
| `repository.add()` | Server Action `addTodo()` | FormData input, Zod validation |
| `repository.get_all()` | Server Component data fetch | Sort by ID, camelCase conversion |
| `repository.update()` | Server Action `updateTodo()` | Partial update, same validation |
| `repository.delete()` | Server Action `deleteTodo()` | Returns void, confirmation in UI |
| `repository.toggle_completion()` | Server Action `toggleTodo()` | Optimistic UI update first |
| `ValidationError` | Zod validation error | Display in form error state |
| `TaskNotFoundError` | Server Action error | Revert optimistic update, toast |

**Risk Analysis**:
1. File system access from Next.js → Mitigated: Server Actions run on Node.js with full fs access
2. Concurrent JSON file access → Mitigated: Atomic writes (temp + rename), eventual consistency accepted
3. React 19 browser support → Mitigated: Target modern browsers only, Next.js polyfills
4. Bundle size with optimistic updates → Mitigated: Keep Client Components <80 lines, monitor with @next/bundle-analyzer

## Phase 1: Design & Contracts

### Data Model (`data-model.md`)

**Entity**: Todo (TypeScript interface)

```typescript
interface Todo {
  id: number;              // Auto-increment, 1 to Number.MAX_SAFE_INTEGER
  title: string;           // Required, non-empty after trim
  description: string;     // Optional, defaults to ""
  isCompleted: boolean;    // Default: false
  createdAt: string;       // ISO 8601 format
}
```

**Validation** (Zod schemas in `lib/validation.ts`):

```typescript
const todoSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(val => val.length > 0, "Task title cannot be empty or whitespace-only"),
  description: z.string().optional().default("")
});
```

**Storage Format** (JSON - Phase 1 compatible):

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

**Note**: JSON uses snake_case (is_completed, created_at) for Phase 1 Python compatibility. TypeScript uses camelCase (isCompleted, createdAt). Serialization/deserialization functions in `lib/storage.ts` handle conversion.

### API Contracts (`contracts/server-actions.md`)

**Server Actions** (in `app/actions/todos.ts`):

1. **getTodos()**: Retrieve all todos sorted by ID
   - Input: None
   - Output: `ActionResult<Todo[]>`
   - Maps to: `repository.get_all()`

2. **addTodo(formData)**: Create new todo with validation
   - Input: FormData with title (required), description (optional)
   - Output: `ActionResult<Todo>`
   - Validation: Zod todoSchema
   - Maps to: `repository.add()`

3. **toggleTodo(id)**: Toggle completion status
   - Input: number (task ID)
   - Output: `ActionResult<Todo>`
   - Optimistic update pattern on client
   - Maps to: `repository.toggle_completion()`

4. **deleteTodo(id)**: Permanently remove todo
   - Input: number (task ID)
   - Output: `ActionResult<void>`
   - Confirmation dialog on client before calling
   - Maps to: `repository.delete()`

5. **updateTodo(id, formData)**: Update title/description
   - Input: number (task ID), FormData with title/description (both optional)
   - Output: `ActionResult<Todo>`
   - Validation: Zod todoUpdateSchema (partial)
   - Maps to: `repository.update()`

**Error Types**:
- `ValidationError` - Zod validation failure (empty title, etc.)
- `TaskNotFoundError` - Task ID doesn't exist
- `StorageError` - File I/O failure
- `UnknownError` - Unexpected errors

### Component Architecture

**Server Components** (no 'use client', run on server):
- `app/page.tsx` - Main page, calls getTodos()
- `components/TodoList.tsx` - Renders list of todos, accepts Todo[] prop

**Client Components** ('use client', run on browser):
- `components/TodoItem.tsx` - Interactive todo row with useOptimistic for toggle/delete
- `components/AddTodoForm.tsx` - Create form with useFormStatus for loading state
- `components/ui/*` - Reusable UI primitives (Button, Input, Dialog, Toast)

**Component Size Enforcement** (Constitution Principle XV):
- Maximum 80 lines per component
- Extract sub-components if exceeding limit
- Functions maximum 50 lines

### Developer Guide (`quickstart.md`)

**Setup Steps**:
1. `cd phase-2`
2. `npm install`
3. `npm run dev`
4. Open http://localhost:3000

**Implementation Order** (by user story priority):
1. P1 - View Todos (MVP foundation)
2. P2 - Create Todos (core interaction)
3. P3 - Toggle Completion (primary action)
4. P4 - Delete Todos (task cleanup)
5. P5 - Edit Todos (update details)

**Testing**:
- Unit tests: Jest + React Testing Library
- Accessibility: axe-core + manual keyboard/screen reader
- Integration: Full CRUD cycle tests

**Performance Targets**:
- Initial load: <2 seconds
- Toggle feedback: <100ms (optimistic)
- Form validation: <200ms
- Handle 1000+ tasks smoothly

## Dependencies & Integration

### External Dependencies

**npm packages** (package.json):
```json
{
  "dependencies": {
    "next": "^14.0.0",
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "zod": "^3.22.0",
    "lucide-react": "^0.300.0"
  },
  "devDependencies": {
    "typescript": "^5.3.0",
    "tailwindcss": "^3.4.0",
    "postcss": "^8.4.0",
    "autoprefixer": "^10.4.0",
    "@types/node": "^20.0.0",
    "@types/react": "^19.0.0",
    "jest": "^29.0.0",
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^6.0.0",
    "@axe-core/react": "^4.8.0"
  }
}
```

### Integration with Phase 1 CLI

**Shared Storage**: Both applications read/write `~/.todo-cli/tasks.json`

**Data Compatibility Requirements**:
- JSON field names MUST use snake_case (is_completed, created_at)
- Date format MUST be ISO 8601 with microseconds
- ID auto-increment MUST continue across applications
- Validation rules MUST match (title non-empty, trimmed)

**Verification Steps**:
1. Create task in CLI → Verify appears in web UI
2. Create task in web UI → Verify appears in CLI
3. Toggle in web UI → Verify status changes in CLI
4. Delete in CLI → Verify disappears from web UI

## Non-Functional Requirements

### Performance

- **SC-001**: Initial page load <2 seconds
  - Strategy: Server Components reduce JavaScript bundle, static generation where possible
- **SC-003**: Toggle feedback <100ms
  - Strategy: useOptimistic hook for instant UI update before server confirmation
- **SC-007**: Handle 1000+ tasks without degradation
  - Strategy: Virtual scrolling if needed, efficient React keys, no unnecessary re-renders
- **SC-008**: Form validation <200ms
  - Strategy: Client-side Zod validation (instant), server-side as backup

### Security

- **Input Validation**: Zod schemas validate all form inputs before processing
- **XSS Prevention**: React automatically escapes output, no dangerouslySetInnerHTML
- **Path Traversal**: Storage path fixed to ~/.todo-cli/tasks.json (no user input)
- **File Permissions**: Ensure directory ~/.todo-cli has appropriate permissions (755)

### Accessibility (WCAG 2.1 Level AA)

- **FR-012**: Keyboard navigable (Tab, Enter, Space, Escape)
- **FR-013**: ARIA labels on all interactive elements
- **SC-006**: Visible focus indicators (Tailwind focus-visible:ring-2)
- **Testing**: axe-core automated checks + manual keyboard/screen reader testing

### Observability

- **Error Logging**: console.error for Server Action failures, user-friendly toast messages
- **Development Logs**: console.log in development only (stripped in production)
- **Performance Monitoring**: Next.js built-in Web Vitals reporting

## Testing Strategy

### Unit Tests

**Tools**: Jest + React Testing Library

**Coverage**:
- Server Actions (getTodos, addTodo, toggleTodo, deleteTodo, updateTodo)
- Validation schemas (todoSchema, todoUpdateSchema)
- Storage helpers (readStorage, writeStorage)

**Example**:
```typescript
describe('addTodo', () => {
  it('creates todo with valid title', async () => { /* ... */ });
  it('rejects empty title', async () => { /* ... */ });
  it('trims whitespace from title', async () => { /* ... */ });
});
```

### Integration Tests

**Coverage**:
- Full CRUD cycle: create → toggle → update → delete
- Phase 1 compatibility: CLI create → web view, web create → CLI view

### Accessibility Tests

**Automated**: axe-core integration in tests

**Manual**:
- Keyboard-only navigation (no mouse)
- Screen reader testing (NVDA on Windows, VoiceOver on macOS)
- Focus indicator visibility
- ARIA label correctness

### Performance Tests

**Metrics** (from success criteria):
- Lighthouse audit: Performance >90, Accessibility >95
- Initial load time <2 seconds (measured)
- Toggle interaction <100ms (measured with useOptimistic)
- Smooth scrolling with 1000+ tasks (manual test)

## Deployment Considerations

### Build Process

```bash
npm run build      # Production build
npm run start      # Run production server locally
npm run type-check # TypeScript validation
npm run lint       # ESLint validation
```

### Environment Variables

```env
# .env.local (optional)
TODO_STORAGE_PATH=/custom/path/tasks.json  # Override storage path
```

### Hosting

**Recommended**: Vercel (optimal for Next.js)
**Alternative**: Any Node.js hosting (Netlify, Railway, fly.io)

**Requirements**:
- Node.js 18+ runtime
- Filesystem access for ~/.todo-cli/tasks.json
- No database needed (file-based storage)

## Success Metrics

**From Specification**:

1. **SC-001**: Load time <2 seconds - Measured with Lighthouse, Chrome DevTools Performance tab
2. **SC-003**: Toggle feedback <100ms - Measured with useOptimistic instant update
3. **SC-004**: Mobile functional at 320px - Tested on real devices and browser DevTools
4. **SC-005**: 95% operation success rate - Monitored in error logs
5. **SC-006**: Keyboard accessible - Verified with manual testing + axe-core
6. **SC-007**: Handle 1000+ tasks - Performance tested with mock data
7. **SC-008**: Validation <200ms - Measured with form interactions
8. **SC-009**: Phase 1 compatibility - Verified with cross-application tests
9. **SC-010**: First-attempt success - User testing or analytics (if deployed)

**Quality Gates Before Merge**:
- ✅ All unit tests passing
- ✅ TypeScript compilation with zero errors
- ✅ ESLint with zero warnings
- ✅ Accessibility audit passing (axe-core)
- ✅ Manual keyboard navigation successful
- ✅ Phase 1 CLI compatibility verified
- ✅ All components <80 lines
- ✅ Constitution compliance validated

## Next Steps

**Ready for `/sp.tasks`**: Generate implementation tasks organized by user story priority (P1→P5)

**Task Generation Preview**:
- Phase 1: Setup (project init, dependencies, base structure)
- Phase 2: Foundational (storage, types, validation)
- Phase 3: User Story 1 - View Todos (MVP)
- Phase 4: User Story 2 - Create Todos
- Phase 5: User Story 3 - Toggle Completion
- Phase 6: User Story 4 - Delete Todos
- Phase 7: User Story 5 - Edit Todos
- Phase 8: Polish (accessibility, performance, documentation)

Each user story phase can be implemented and tested independently, enabling incremental delivery starting with MVP (P1+P2).
