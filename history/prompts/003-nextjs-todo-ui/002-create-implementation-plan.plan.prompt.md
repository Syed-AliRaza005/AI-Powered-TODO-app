---
id: 002
title: Create Next.js Todo Implementation Plan
stage: plan
date: 2025-12-25
surface: agent
model: claude-sonnet-4-5-20250929
feature: 003-nextjs-todo-ui
branch: 003-nextjs-todo-ui
user: ali_raza
command: /sp.plan
labels: ["planning", "nextjs", "frontend", "architecture", "design"]
links:
  spec: specs/003-nextjs-todo-ui/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-nextjs-todo-ui/plan.md
  - specs/003-nextjs-todo-ui/research.md
  - specs/003-nextjs-todo-ui/data-model.md
  - specs/003-nextjs-todo-ui/quickstart.md
  - specs/003-nextjs-todo-ui/contracts/server-actions.md
tests:
  - none
---

## Prompt

/sp.plan

## Response snapshot

Created comprehensive implementation plan for Next.js Todo Web UI following Constitution v2.0.0 Phase 2 Frontend Architecture principles.

**Planning Artifacts Created:**

1. **plan.md** - Complete implementation plan
   - Constitution Check: ALL 7 Phase 2 principles (IX-XV) PASSED
   - Technical context with performance goals and constraints
   - Project structure for Next.js 14 App Router (phase-2/)
   - Success metrics mapped to 10 specification criteria

2. **research.md** (Phase 0) - Technology decisions
   - 10 technology choices with rationale and alternatives
   - Next.js 14 App Router (Constitution mandate)
   - Tailwind CSS + lucide-react (Constitution mandate)
   - Zod validation + TypeScript strict mode
   - React 19 hooks (useOptimistic, useFormStatus)
   - Migration mapping: Python repository methods → TypeScript Server Actions
   - Risk analysis with mitigation strategies

3. **data-model.md** (Phase 1) - TypeScript data model
   - Todo interface (id, title, description, isCompleted, createdAt)
   - Zod schemas (todoSchema, todoUpdateSchema) with validation rules
   - JSON storage format (Phase 1 CLI compatible, snake_case)
   - Serialization/deserialization (camelCase ↔ snake_case)
   - State transitions and error types
   - Data model versioning strategy

4. **contracts/server-actions.md** (Phase 1) - API contracts
   - 5 Server Actions: getTodos, addTodo, toggleTodo, deleteTodo, updateTodo
   - ActionResult type wrapper (success/error responses)
   - Error types: ValidationError, TaskNotFoundError, StorageError, UnknownError
   - Optimistic update patterns for toggle/delete
   - Storage helpers (internal): readStorage, writeStorage, getStoragePath
   - Testing contract with unit/integration test examples

5. **quickstart.md** (Phase 1) - Developer guide
   - Quick setup (5 minutes): npm install → npm run dev
   - Project structure with file-by-file breakdown
   - Technology stack table
   - Implementation order by user story priority (P1→P5)
   - Component development patterns (Server vs Client Components)
   - Storage implementation with Phase 1 compatibility
   - Testing guide (Jest, accessibility, performance)
   - Debugging common issues
   - Deployment instructions (Vercel recommended)

**Key Design Decisions:**

**Migration Strategy** (Constitution Principle IX):
- Systematic mapping from Phase 1 Python CLI to Next.js web UI
- Preserved validation rules: title.trim(), non-empty check
- Preserved error handling: ValidationError, TaskNotFoundError patterns
- 100% data compatibility via shared ~/.todo-cli/tasks.json

**Architecture** (Constitution Principle X):
- App Router structure: app/ (routing), components/ (UI), lib/ (business logic)
- Server Components default: TodoList, page.tsx (no 'use client')
- Client Components selective: TodoItem, AddTodoForm ('use client' for interactivity)

**Type Safety** (Constitution Principle XI):
- TypeScript 5.x strict mode (noImplicitAny, strictNullChecks)
- Zod schemas with type inference (todoSchema, todoUpdateSchema)
- No `any` types policy enforced

**Performance** (Constitution Principle XIII):
- useOptimistic for <100ms toggle feedback (SC-003)
- useFormStatus for loading states (FR-014)
- Server Components reduce JavaScript bundle (<100 KB target)
- Atomic file writes prevent corruption (temp + rename pattern)

**Accessibility** (Constitution Principle XII):
- WCAG 2.1 Level AA compliance (FR-012, FR-013, SC-006)
- Keyboard navigation (Tab, Enter, Space, Escape)
- ARIA labels on all interactive elements
- Screen reader testing (NVDA, VoiceOver)
- Focus indicators (Tailwind focus-visible:ring-2)

**Component Patterns** (Constitution Principles XIV, XV):
- TodoList (Server Component) - fetches todos
- TodoItem (Client Component) - interactive with useOptimistic
- AddTodoForm (Client Component) - form with useFormStatus
- Component size limit: <80 lines (extract sub-components if exceeding)

**Storage Integration:**
- Shared JSON file: ~/.todo-cli/tasks.json
- Format: { next_id, tasks[] } with snake_case fields
- Atomic writes: temp file + rename (prevents corruption)
- Error handling: corrupted file → backup + fresh start

**Testing Strategy:**
- Unit tests: Jest + React Testing Library (Server Actions, components)
- Integration: Full CRUD cycle + Phase 1 CLI compatibility verification
- Accessibility: axe-core automated + manual keyboard/screen reader
- Performance: Lighthouse audit, 1000+ tasks stress test

**Success Metrics Validation:**
- SC-001: <2s load time (Server Components, bundle optimization)
- SC-003: <100ms toggle (useOptimistic instant feedback)
- SC-004: 320px mobile responsive (Tailwind mobile-first)
- SC-006: Keyboard accessible (semantic HTML, ARIA, focus indicators)
- SC-007: 1000+ tasks smooth (virtual scrolling if needed)
- SC-009: Phase 1 compatible (shared JSON, same validation)

## Outcome

- ✅ Impact: Comprehensive implementation plan with 5 detailed design artifacts ready for task generation
- 🧪 Tests: none (planning artifacts)
- 📁 Files: plan.md, research.md, data-model.md, quickstart.md, contracts/server-actions.md
- 🔁 Next prompts: Run `/sp.tasks` to generate implementation tasks organized by user story priority (P1→P5)
- 🧠 Reflection: Plan successfully operationalizes Constitution v2.0.0 Phase 2 principles into concrete technical decisions. All 7 constitution gates passed (IX-XV). Migration mapping provides clear path from Phase 1 Python CLI to Phase 2 Next.js web UI while maintaining 100% data compatibility. Component architecture optimizes for performance (Server Components default) and UX (optimistic updates). Developer guide enables immediate implementation start with clear patterns and examples.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): Constitution Check validation - PASS (7/7 principles), Specification alignment - PASS (all 15 FRs addressed), Success criteria coverage - PASS (10/10 SCs mapped)
- Prompt variant (if applicable): constitution-driven-plan-v1
- Next experiment (smallest change to try): Consider adding performance budget specifics (LCP, FID, CLS targets) for more granular optimization guidance
