<!--
  Sync Impact Report:
  - Version change: 1.0.0 → 2.0.0 (Major update: Added Phase 2 Frontend Architecture)
  - Modified principles: None (backend principles preserved)
  - Added sections:
    * Phase 2 Frontend Architecture (7 new principles)
    * Next.js 14 development workflow
    * Frontend-specific governance rules
  - Removed sections: None
  - Templates status:
    ✅ .specify/templates/plan-template.md (aligned with constitution checks)
    ✅ .specify/templates/spec-template.md (aligned with requirements structure)
    ✅ .specify/templates/tasks-template.md (aligned with testing discipline)
    ⚠️  Need to create phase-2 specific templates for Next.js components
  - Follow-up TODOs:
    * Consider creating component checklist template for phase-2
    * Update agent.md and claude.md in phase-2 folder if needed
-->

# Todo Application Constitution - Full Stack

**Project**: Todo Application (Phase 1: CLI + Phase 2: Next.js Web UI)

## Core Principles - Phase 1: Backend & CLI (Python)

### I. Modular Architecture (NON-NEGOTIABLE)

**MUST maintain clear separation of concerns across three layers:**
- **Models layer** (`models.py`): Data structures only - Task entity with id, title, description, is_completed, created_at
- **Repository layer** (`repository.py`): State management and business logic - CRUD operations, ID auto-increment, file-based persistence (List[Task])
- **CLI layer** (`main.py`): User interface only - command parsing, display formatting, user interaction loop

**Rationale**: Modular design enables independent testing, easier maintenance, and clear responsibility boundaries. Each layer can be modified without affecting others.

### II. Type Safety First

**MUST use Python 3.13+ type hints everywhere:**
- All function signatures MUST include parameter types and return types
- All class attributes MUST be type-annotated
- Use `typing` module for complex types (List, Dict, Optional, etc.)
- No `Any` types except when absolutely necessary with justification

**Rationale**: Type hints catch errors at development time, serve as inline documentation, and enable better IDE support and refactoring.

### III. Test-First Development (NON-NEGOTIABLE)

**MUST follow Red-Green-Refactor cycle:**
1. Write tests that fail (RED)
2. Get user approval on test coverage
3. Implement minimal code to pass tests (GREEN)
4. Refactor while keeping tests green (REFACTOR)

**Test Requirements:**
- Unit tests for repository operations (add, list, update, delete, toggle)
- Integration tests for CLI commands
- Edge case tests: empty input, invalid IDs, non-existent tasks
- MUST use pytest framework

**Rationale**: TDD ensures comprehensive test coverage, prevents regressions, and validates requirements before implementation.

### IV. Input Validation & Error Handling

**MUST validate all user inputs and handle errors gracefully:**
- Empty or whitespace-only titles MUST be rejected with clear error message
- Invalid ID formats (non-numeric) MUST be caught and reported
- Non-existent IDs MUST return user-friendly "Task not found" message
- No application crashes - all errors caught and displayed to user

**Error Output Requirements:**
- Error messages MUST be clear, actionable, and user-friendly
- MUST distinguish between validation errors and system errors
- MUST use stderr for error output

**Rationale**: Robust error handling ensures application stability and provides excellent user experience.

### V. CLI Excellence with Rich Library

**MUST use Rich library for all CLI output:**
- Tables for task listings with proper formatting
- Status indicators: `[X]` for completed, `[ ]` for incomplete
- Color coding: green for completed, default for incomplete
- Clear command prompts and instructions
- Consistent formatting across all commands

**Command Interface Requirements:**
- Interactive menu-driven interface
- Clear command names: add, list, update, delete, done (toggle), exit
- Immediate feedback for all operations
- Display updated list after modifications

**Rationale**: Rich CLI output improves usability and creates a professional user experience.

### VI. UV Package Manager Standard

**MUST use UV for all dependency and execution management:**
- Initialize projects with `uv init`
- Run application with `uv run main.py` or `uv run python main.py`
- Manage dependencies through UV (not pip directly)
- Include pyproject.toml configuration

**Rationale**: UV provides fast, reliable dependency resolution and execution environment management for Python 3.13+.

### VII. Performance: File-Based Persistence

**MUST maintain O(n) or better performance:**
- Use dictionary lookups (O(1)) for ID-based operations where beneficial
- Keep task list in memory (List[Task])
- Auto-increment IDs starting from 1
- File persistence to ~/.todo-cli/tasks.json
- Auto-save after every operation

**Rationale**: File-based storage provides data persistence while maintaining fast in-memory operations for the CLI.

### VIII. Code Quality Standards

**MUST follow PEP 8 style guide:**
- 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Snake_case for functions and variables
- PascalCase for classes
- Clear, descriptive naming throughout

**Documentation Requirements:**
- Docstrings for all public classes and functions
- Inline comments for complex logic only
- README.md with setup and usage instructions
- Clear example usage in documentation

**Rationale**: Consistent code style and documentation ensure maintainability and ease onboarding.

## Core Principles - Phase 2: Frontend Web UI (Next.js)

### IX. Legacy Migration Pattern (NON-NEGOTIABLE)

**MUST analyze Phase 1 console logic first:**
- Extract core CRUD functions from phase-1 (add, delete, update, toggle, list)
- Map Python repository methods to Next.js Server Actions
- Preserve business logic semantics (validation rules, error handling patterns)
- Maintain data model compatibility (Task entity structure)

**Migration Mapping:**
- `repository.add_task()` → Server Action `addTodo()`
- `repository.list_tasks()` → Server Component data fetching
- `repository.update_task()` → Server Action `updateTodo()`
- `repository.delete_task()` → Server Action `deleteTodo()`
- `repository.toggle_task()` → Server Action `toggleTodo()`

**Rationale**: Systematic migration from CLI to web UI ensures business logic consistency and prevents reimplementation errors.

### X. App Router Architecture (NON-NEGOTIABLE)

**MUST use Next.js 14 App Router structure:**
- Page layouts in `/app` directory
- Reusable UI components in `/components/ui`
- Business logic and utilities in `/lib`
- Server Actions in `/app/actions` or colocated with pages
- Type definitions in `/types` or colocated

**Directory Structure:**
```
phase-2/
├── app/
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Main todo page (Server Component)
│   └── actions/
│       └── todos.ts         # Server Actions for CRUD
├── components/
│   ├── TodoList.tsx         # Server Component
│   ├── TodoItem.tsx         # Client Component
│   └── AddTodoForm.tsx      # Client Component
├── lib/
│   ├── types.ts             # TypeScript interfaces
│   └── validation.ts        # Zod schemas
└── public/                  # Static assets
```

**Rationale**: App Router provides better performance, automatic code splitting, and Server Components for optimal initial load.

### XI. Strict Type Safety (NON-NEGOTIABLE)

**MUST convert all data structures to TypeScript:**
- Define interfaces for all entities (Task, TodoFormData, etc.)
- Use Zod for runtime validation of form inputs and API data
- Enable strict mode in tsconfig.json
- No `any` types without explicit justification

**Type Requirements:**
```typescript
// Derived from phase-1 models.py
interface Todo {
  id: number;
  title: string;
  description: string;
  isCompleted: boolean;
  createdAt: string; // ISO date string
}

// Zod schema for form validation
const todoSchema = z.object({
  title: z.string().min(1, "Title cannot be empty"),
  description: z.string().optional(),
});
```

**Rationale**: TypeScript + Zod provides both compile-time and runtime type safety, catching errors before production.

### XII. UI Execution Standards

**MUST implement professional, accessible UI:**
- Tailwind CSS for all styling (no inline CSS, no CSS modules)
- Glassmorphism or Clean Minimalist theme as default
- `lucide-react` for all icons (no other icon libraries)
- Mobile-first responsive design (breakpoints: sm, md, lg, xl)
- ARIA labels and keyboard navigation for accessibility

**Theme Requirements:**
- Consistent color palette defined in tailwind.config
- Dark mode support using Tailwind's dark: variant
- Smooth transitions and hover states
- Proper focus indicators for keyboard users

**Rationale**: Tailwind provides utility-first styling with excellent performance, and lucide-react offers consistent, tree-shakeable icons.

### XIII. State Management & Performance

**MUST use React 19 features for optimal UX:**
- `useOptimistic` for instant UI feedback on todo toggle/delete
- `useFormStatus` for form submission loading states
- Server Components by default (no 'use client' unless necessary)
- Client Components only for interactivity (forms, toggles, animations)

**Optimistic Update Pattern:**
```typescript
// In TodoItem.tsx (Client Component)
const [optimisticTodo, setOptimisticTodo] = useOptimistic(todo);

const handleToggle = async () => {
  setOptimisticTodo({ ...todo, isCompleted: !todo.isCompleted });
  await toggleTodo(todo.id);
};
```

**Rationale**: Optimistic updates provide instant feedback, making the app feel fast even with network latency.

### XIV. Component Pattern (NON-NEGOTIABLE)

**MUST split UI into atomic, reusable components:**
- **TodoList** (Server Component): Fetches data, renders list
- **TodoItem** (Client Component): Interactive todo row with toggle/delete
- **AddTodoForm** (Client Component): Form with Server Action submission

**Component Rules:**
- Keep components under 80 lines
- Extract sub-components if logic becomes complex
- Use Server Components by default
- Mark Client Components with 'use client' directive
- Colocate related components in feature folders

**File Structure Example:**
```
components/
├── TodoList.tsx              # Server Component (no 'use client')
├── TodoItem.tsx              # Client Component ('use client')
├── AddTodoForm.tsx           # Client Component ('use client')
└── ui/
    ├── Button.tsx            # Reusable UI primitives
    └── Input.tsx
```

**Rationale**: Small, focused components improve readability, testability, and reusability. Server Components reduce JavaScript bundle size.

### XV. Code Style & Self-Documentation

**MUST write clean, self-documenting code:**
- Descriptive variable names (avoid abbreviations)
- Functions under 50 lines - break down complex logic
- Components under 80 lines - extract sub-components
- Minimal comments (code should be self-explanatory)
- JSDoc for public APIs and complex utility functions

**Naming Conventions:**
- Components: PascalCase (TodoList, AddTodoForm)
- Functions: camelCase (addTodo, toggleTodo)
- Constants: SCREAMING_SNAKE_CASE (MAX_TITLE_LENGTH)
- Files: match component name (TodoList.tsx)

**Rationale**: Self-documenting code reduces maintenance burden and improves team collaboration.

## Development Workflow

### Phase 1: Backend CLI (Complete)
1. ✅ Initialize UV project with `uv init`
2. ✅ Define project structure (models.py, repository.py, main.py)
3. ✅ Setup pyproject.toml with dependencies (Rich, pytest)
4. ✅ Implement file persistence to ~/.todo-cli/tasks.json
5. ✅ Create comprehensive README.md

### Phase 2: Frontend Web UI (Current)
1. Analyze Phase 1 console logic (models.py, repository.py)
2. Setup Next.js 14 project with TypeScript + Tailwind
3. Define TypeScript interfaces based on Python Task model
4. Create Zod schemas for form validation
5. Implement Server Actions for CRUD operations
6. Build component hierarchy (TodoList → TodoItem → AddTodoForm)
7. Add optimistic updates and loading states
8. Implement responsive design and accessibility
9. Test across devices and browsers
10. Document setup and deployment

### Phase 3: Integration & Deployment (Future)
1. Connect Next.js frontend to Python backend API (if needed)
2. Setup deployment pipeline (Vercel for frontend, etc.)
3. Configure environment variables
4. Performance testing and optimization
5. User acceptance testing

## Governance

### Amendment Process
- Constitution amendments require documentation in ADR (Architecture Decision Record)
- Version increments follow semantic versioning:
  - MAJOR: Non-negotiable principles removed or redefined, architectural paradigm shift
  - MINOR: New principles added or expanded guidance (like Phase 2 addition)
  - PATCH: Clarifications or wording improvements
- All changes require approval before implementation

### Compliance Requirements
- All pull requests MUST be validated against constitution principles
- Violations of NON-NEGOTIABLE principles MUST be rejected
- Complexity additions MUST be justified in writing
- Code reviews MUST verify:
  - **Phase 1**: Type safety, test coverage, modular structure, PEP 8 compliance
  - **Phase 2**: Type safety (TS + Zod), component size, accessibility, Server Component usage

### Quality Gates

**Phase 1 (Backend/CLI):**
- All pytest tests MUST pass before merge
- Type checking MUST pass (mypy)
- PEP 8 compliance MUST be validated (ruff)
- No unhandled exceptions in production code paths

**Phase 2 (Frontend):**
- TypeScript compilation MUST pass (tsc --noEmit)
- ESLint MUST pass with zero warnings
- All components MUST be under 80 lines
- Accessibility checks MUST pass (axe-core or similar)
- No 'any' types without justification
- Server Components MUST be default (Client Components only when necessary)

### Cross-Phase Consistency
- Data model MUST match between Python (phase-1) and TypeScript (phase-2)
- Business logic semantics MUST be preserved during migration
- Error handling patterns MUST be consistent
- Validation rules MUST match between CLI and Web UI

**Version**: 2.0.0 | **Ratified**: 2025-12-24 | **Last Amended**: 2025-12-25
