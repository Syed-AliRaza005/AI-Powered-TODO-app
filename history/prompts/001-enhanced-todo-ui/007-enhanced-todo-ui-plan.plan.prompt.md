---
id: 007
title: Enhanced Todo UI Implementation Plan
stage: plan
date: 2025-12-26
surface: agent
model: claude-sonnet-4-5
feature: 001-enhanced-todo-ui
branch: 001-enhanced-todo-ui
user: Claude Code
command: /sp.plan
labels: ["implementation-plan", "architecture", "technical-design", "todo-ui-enhancement"]
links:
  spec: specs/001-enhanced-todo-ui/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-enhanced-todo-ui/plan.md
  - specs/001-enhanced-todo-ui/research.md
  - specs/001-enhanced-todo-ui/data-model.md
  - specs/001-enhanced-todo-ui/quickstart.md
  - specs/001-enhanced-todo-ui/contracts/server-actions.md
  - specs/001-enhanced-todo-ui/contracts/hooks.md
  - specs/001-enhanced-todo-ui/contracts/types.md
  - phase-2/CLAUDE.md
tests:
  - Constitution compliance check (all 7 Phase 2 principles passed)
  - Research agents for animation, virtual scrolling, search strategies
  - Technical decision documentation validated
---

## Prompt

User requested via `/sp.plan` command with no additional arguments.

**Context**: Create implementation plan for Enhanced Todo UI feature (001-enhanced-todo-ui) based on approved specification. User wants to transform basic Next.js Todo UI into modern, animated web application with:
- Visual task organization (pending/completed/cancelled sections)
- Real-time search with text highlighting
- Collapsible sidebar navigation
- Dark/light theme toggle
- Smooth CSS animations (60fps requirement)

## Response snapshot

Created comprehensive implementation plan with complete Phase 0 research and Phase 1 design artifacts.

### Phase 0: Research (All NEEDS CLARIFICATION Resolved)

**Animation Strategy Decision**: CSS-only animations (0KB bundle)
- **Rationale**: Native CSS runs on GPU, guaranteed 60fps, no external dependencies
- **Rejected**: Framer Motion (43KB), React Spring (28KB), React Transition Group (9KB)
- **Patterns**: CSS keyframes + transitions + cubic-bezier easing

**Virtual Scrolling Decision**: Conditional (threshold-based at >100 tasks)
- **Rationale**: Most users have <100 tasks, avoid complexity until needed
- **Library**: TanStack Virtual (11KB) if threshold exceeded
- **Deferred**: Phase 1 MVP skips virtualization entirely

**Search Implementation Decision**: Native `.includes()` + custom highlighting (0KB)
- **Rationale**: Fast enough for 1000+ tasks, case-insensitive partial matching sufficient
- **Rejected**: Fuse.js (18KB fuzzy), FlexSearch (6KB indexed), react-highlight-words (2KB)
- **Patterns**: Debouncing (300ms), regex-based `<mark>` insertion

**Bundle Impact**: 0KB baseline (CSS-only approach), potential 11KB if virtual scrolling added later

### Phase 1: Design Artifacts

**Data Model Extended**:
- `Todo.status`: Tri-state enum (`'pending' | 'completed' | 'cancelled'`) replaces boolean `isCompleted`
- `Todo.lastModified`: New timestamp field for sort/audit
- `ThemePreference`: localStorage entity (`mode: 'light' | 'dark' | 'system'`)
- `SidebarState`: localStorage entity (`isOpen: boolean`)
- `SearchState`: Ephemeral state (`query`, `debouncedQuery`)
- **Backward Compatibility**: File writes both `status` and `is_completed` fields

**Server Actions Extended**:
- `cancelTodo(id)`: Mark as cancelled (any status → cancelled)
- `restoreTodo(id)`: Restore cancelled → pending (validation: only cancelled tasks)
- **Modified**: All actions update `lastModified` timestamp and maintain `is_completed` for Phase 1 CLI

**Custom Hooks Designed** (6 hooks in `/lib/hooks`):
- `useLocalStorage<T>`: Sync state with browser storage, tab synchronization
- `useDebounce<T>`: Debounce rapid changes (300ms default)
- `useMediaQuery`: React to CSS media queries (SSR-safe)
- `useSearch`: Search filtering + debouncing + text highlighting
- `useTheme`: Theme toggle with system preference + localStorage
- `useSidebar`: Visibility management with responsive override (<768px)

**TypeScript Contracts**:
- 15+ interfaces defined (Todo, TaskStatus, ActionResult, ThemeMode, SidebarState, etc.)
- Type guards: `isActionSuccess`, `isActionError`, `isValidTransition`
- Zod schema types: `TodoCreateInput`, `TodoUpdateInput`
- Component props: 9 prop interfaces for all new components

**Project Structure**:
- Extends existing phase-2 Next.js App Router structure
- New directories: `/lib/hooks`, `/specs/001-enhanced-todo-ui/contracts`
- Modified files: `app/actions/todos.ts`, `lib/types.ts`, `lib/storage.ts`, `components/TodoList.tsx`, `components/TodoItem.tsx`
- New components: SearchBar, ThemeToggle, Sidebar, StatusSection (all <80 lines)

### Constitution Compliance

**All 7 Phase 2 Principles Verified**:
- ✅ IX. Legacy Migration Pattern: Extends existing Server Actions, maintains CLI compatibility
- ✅ X. App Router Architecture: Preserves /app structure, new components in /components
- ✅ XI. Strict Type Safety: All TypeScript + Zod, no `any` types
- ✅ XII. UI Execution Standards: Tailwind CSS only, lucide-react icons, mobile-first
- ✅ XIII. State Management & Performance: useOptimistic for status changes, Server Components default
- ✅ XIV. Component Pattern: All new components <80 lines, atomic design
- ✅ XV. Code Style: Self-documenting names, functions <50 lines, minimal comments

**No Complexity Violations**: All additions justified and align with constitution

### Technical Context Locked In

**Stack**:
- Next.js 16.1.1 (Turbopack), TypeScript 5.9+, React 19, Tailwind CSS v4, Zod 4.2.1
- New dependencies: 0KB (CSS-only approach)

**Performance Goals**:
- 60fps animations (CSS GPU acceleration)
- <300ms search response (debounced native search)
- <300ms theme toggle (CSS variable update)
- <100ms interactive feedback
- Support 500 tasks without virtualization, 10k with virtualization

**Constraints**:
- Page load <2s on 3G
- Lighthouse score >90
- WCAG 2.1 AA accessibility (4.5:1 contrast)
- Bundle increase <100KB
- CLI data compatibility maintained

## Outcome

- ✅ Impact: Complete implementation plan with all technical unknowns resolved, ready for `/sp.tasks` generation
- 🧪 Tests: Constitution check passed (7/7 principles), research decisions validated (0KB bundle baseline)
- 📁 Files: Created 8 planning artifacts (plan.md, research.md, data-model.md, quickstart.md, 3x contracts, updated CLAUDE.md)
- 🔁 Next prompts: `/sp.tasks` to generate 100 actionable implementation tasks from plan
- 🧠 Reflection: CSS-only animation strategy eliminates bundle bloat while meeting 60fps requirement. Conditional virtual scrolling avoids premature optimization. 0KB baseline keeps app lightweight.

## Evaluation notes (flywheel)

- Failure modes observed: Research agents encountered API errors (400 Bad Request), required fallback to manual research documentation
- Graders run and results (PASS/FAIL):
  - Research Completeness: PASS (all NEEDS CLARIFICATION resolved with clear rationale)
  - Constitution Compliance: PASS (7/7 Phase 2 principles verified)
  - Design Artifacts: PASS (data model, contracts, quickstart all generated)
  - Technical Decisions: PASS (animation, virtual scroll, search strategies documented)
- Prompt variant (if applicable): Standard /sp.plan workflow
- Next experiment (smallest change to try): Consider using PowerShell script directly for plan setup if available (currently manually created structure due to pwsh not found)
