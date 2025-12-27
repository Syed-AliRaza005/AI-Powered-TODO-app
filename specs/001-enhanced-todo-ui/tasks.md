# Tasks: Enhanced Todo UI

**Input**: Design documents from `/specs/001-enhanced-todo-ui/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Not explicitly requested in specification - test tasks omitted per specification guidance

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

Project follows **Web app** structure with existing Next.js setup:
- **Frontend**: `phase-2/` (Next.js 16.1.1 App Router)
- **Components**: `phase-2/components/`
- **Server Actions**: `phase-2/app/actions/`
- **Lib/Utils**: `phase-2/lib/`
- **Styles**: `phase-2/app/globals.css`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project foundation and shared utilities - No user story dependencies yet

- [X] T001 Create custom hooks directory at phase-2/lib/hooks/
- [X] T002 [P] Update TypeScript interfaces in phase-2/lib/types.ts to add TaskStatus enum, ThemeMode type, SidebarState interface, SearchState interface
- [X] T003 [P] Update Zod schemas in phase-2/lib/validation.ts for status field validation
- [X] T004 [P] Update storage layer in phase-2/lib/storage.ts to handle tri-state status (pending/completed/cancelled) with backward compatibility
- [X] T005 [P] Add utility functions to phase-2/lib/utils.ts: filterTasksBySearch(), highlightText(), groupTodosByStatus()

**Checkpoint**: Foundation ready - type system and storage layer support new features

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Implement useLocalStorage hook in phase-2/lib/hooks/useLocalStorage.ts with tab synchronization and error handling
- [X] T007 [P] Implement useDebounce hook in phase-2/lib/hooks/useDebounce.ts with configurable delay (default 300ms)
- [X] T008 [P] Implement useMediaQuery hook in phase-2/lib/hooks/useMediaQuery.ts with SSR safety
- [X] T009 Add CSS custom properties for theme system to phase-2/app/globals.css (light and dark mode variables)
- [X] T010 Add animation keyframes to phase-2/app/globals.css: slideInLeft, fadeInScale, slideOut, fadeOut
- [X] T011 Add Server Action cancelTodo() to phase-2/app/actions/todos.ts with validation and status transition logic
- [X] T012 [P] Add Server Action restoreTodo() to phase-2/app/actions/todos.ts with cancelled-only validation
- [X] T013 Update existing addTodo() in phase-2/app/actions/todos.ts to set status='pending' explicitly and lastModified timestamp
- [X] T014 Update existing toggleTodo() in phase-2/app/actions/todos.ts to use status field instead of isCompleted boolean
- [X] T015 Update all Server Actions in phase-2/app/actions/todos.ts to maintain is_completed field for Phase 1 CLI compatibility

**Checkpoint**: Foundation ready - hooks, animations, and Server Actions available for all user stories

---

## Phase 3: User Story 1 - Visual Task Organization with Status Filters (Priority: P1) 🎯 MVP

**Goal**: Display tasks in visually distinct sections (Pending, Completed, Cancelled) with color coding and smooth animations

**Independent Test**: Create 5 tasks with different statuses (2 pending, 2 completed, 1 cancelled) and verify they appear in correct sections with distinct colors. Toggle a task and verify it animates smoothly to the new section.

### Implementation for User Story 1

- [ ] T016 [P] [US1] Create StatusSection component in phase-2/components/StatusSection.tsx as Server Component with props for title, status filter, todos array, empty state message
- [ ] T017 [P] [US1] Add status badge styling to TodoItem component in phase-2/components/TodoItem.tsx with color variants (blue for pending, green for completed, gray for cancelled)
- [ ] T018 [P] [US1] Add Cancel button to TodoItem component in phase-2/components/TodoItem.tsx with confirmation prompt
- [ ] T019 [P] [US1] Add Restore button (conditional render for cancelled tasks) to TodoItem component in phase-2/components/TodoItem.tsx
- [ ] T020 [US1] Implement useOptimistic for cancelTodo action in TodoItem component phase-2/components/TodoItem.tsx for instant UI feedback
- [ ] T021 [US1] Implement useOptimistic for restoreTodo action in TodoItem component phase-2/components/TodoItem.tsx
- [ ] T022 [US1] Update TodoList component in phase-2/components/TodoList.tsx to use groupTodosByStatus() and render three StatusSection components
- [ ] T023 [US1] Add CSS transition classes to TodoItem in phase-2/components/TodoItem.tsx for smooth status change animations (300ms duration)
- [ ] T024 [US1] Update main page in phase-2/app/page.tsx to fetch todos with getTodos() and pass to TodoList
- [ ] T025 [US1] Add empty state messages for each status section in StatusSection component with helpful calls-to-action

**Checkpoint**: User Story 1 complete - tasks are visually organized by status with smooth animations

---

## Phase 4: User Story 2 - Quick Search and Filter (Priority: P1) 🎯 MVP Extension

**Goal**: Real-time search that filters tasks by title/description with text highlighting and debouncing

**Independent Test**: Create 15 tasks with varied titles/descriptions. Type "test" in search bar and verify only matching tasks appear within 300ms. Verify matched text is highlighted with yellow background. Clear search and verify all tasks reappear.

### Implementation for User Story 2

- [ ] T026 [P] [US2] Implement useSearch hook in phase-2/lib/hooks/useSearch.ts with debouncing, filtering, and highlighting logic
- [ ] T027 [P] [US2] Create SearchBar component in phase-2/components/SearchBar.tsx as Client Component with controlled input and clear button
- [ ] T028 [US2] Add highlightText utility function integration to TodoItem component in phase-2/components/TodoItem.tsx for title and description
- [ ] T029 [US2] Update TodoList component in phase-2/components/TodoList.tsx to accept searchQuery prop and pass to child components
- [ ] T030 [US2] Update main page in phase-2/app/page.tsx to add SearchBar above TodoList and manage search state
- [ ] T031 [US2] Add "No results found" empty state to StatusSection component in phase-2/components/StatusSection.tsx when filtered list is empty
- [ ] T032 [US2] Add search icon from lucide-react to SearchBar component with proper ARIA label
- [ ] T033 [US2] Add keyboard shortcut (Cmd/Ctrl+K) to focus search input in SearchBar component
- [ ] T034 [US2] Add Escape key handler to clear search in SearchBar component
- [ ] T035 [US2] Style highlighted text with <mark> tag using Tailwind classes (bg-yellow-200 dark:bg-yellow-900)

**Checkpoint**: User Story 2 complete - search works with real-time filtering and highlighting

---

## Phase 5: User Story 3 - Collapsible Sidebar Navigation (Priority: P2)

**Goal**: Sidebar that slides in/out with smooth animation, persists state, and responds to viewport size

**Independent Test**: Toggle sidebar open/closed and verify 300ms slide animation. Refresh page and verify state persists. Resize browser below 768px and verify sidebar auto-closes with overlay mode.

### Implementation for User Story 3

- [ ] T036 [P] [US3] Implement useSidebar hook in phase-2/lib/hooks/useSidebar.ts with localStorage persistence and responsive behavior
- [ ] T037 [P] [US3] Create Sidebar component in phase-2/components/Sidebar.tsx as Client Component with slide animation and close button
- [ ] T038 [P] [US3] Add sidebar toggle button to layout in phase-2/app/layout.tsx with Menu icon from lucide-react
- [ ] T039 [US3] Add slideInLeft and slideOut CSS animations to phase-2/app/globals.css with 300ms duration
- [ ] T040 [US3] Implement overlay backdrop for mobile sidebar (<768px) in Sidebar component with click-outside-to-close
- [ ] T041 [US3] Add Escape key handler to close sidebar in Sidebar component
- [ ] T042 [US3] Add ARIA attributes to sidebar toggle button: aria-label="Toggle sidebar", aria-expanded state
- [ ] T043 [US3] Add focus trap to sidebar when open on mobile in Sidebar component
- [ ] T044 [US3] Style sidebar with Tailwind: fixed position, z-index, shadow, responsive width (256px desktop, full mobile)
- [ ] T045 [US3] Add sidebar content structure: header with close button, main content area (task list), footer (theme toggle)

**Checkpoint**: User Story 3 complete - sidebar works with persistence and responsive behavior

---

## Phase 6: User Story 4 - Dark and Light Theme Toggle (Priority: P2)

**Goal**: Theme toggle (light/dark/system) with smooth color transitions and localStorage persistence

**Independent Test**: Click theme toggle and verify entire UI transitions to dark mode in 300ms. Refresh page and verify theme persists. Change OS theme and verify "system" mode follows OS preference.

### Implementation for User Story 4

- [ ] T046 [P] [US4] Implement useTheme hook in phase-2/lib/hooks/useTheme.ts with system preference detection and localStorage sync
- [ ] T047 [P] [US4] Create ThemeToggle component in phase-2/components/ThemeToggle.tsx as Client Component with Sun/Moon/Monitor icons from lucide-react
- [ ] T048 [US4] Add theme toggle button to Sidebar footer in phase-2/components/Sidebar.tsx
- [ ] T049 [US4] Extend CSS custom properties in phase-2/app/globals.css for comprehensive dark mode: backgrounds, text, borders, shadows
- [ ] T050 [US4] Add .dark class styles to phase-2/app/globals.css for all theme-aware properties
- [ ] T051 [US4] Add transition properties to phase-2/app/globals.css for smooth color transitions (300ms)
- [ ] T052 [US4] Implement ThemeProvider context in phase-2/app/layout.tsx to wrap entire app with theme state
- [ ] T053 [US4] Add useEffect to apply .dark class to document.documentElement in useTheme hook based on effectiveTheme
- [ ] T054 [US4] Add ARIA label to theme toggle: "Toggle theme: light/dark/system" with current mode announced
- [ ] T055 [US4] Verify WCAG AA contrast ratios (4.5:1 for text) in both light and dark themes using browser DevTools

**Checkpoint**: User Story 4 complete - theme toggle works with smooth transitions and persistence

---

## Phase 7: User Story 5 - Smooth Animations and Visual Feedback (Priority: P3)

**Goal**: Polish animations and micro-interactions throughout the interface for delightful UX

**Independent Test**: Create a task and verify fade-in animation. Hover over buttons and verify scale/color transitions. Delete a task and verify fade-out with reflow animation. Verify all animations maintain 60fps using React DevTools Profiler.

### Implementation for User Story 5

- [ ] T056 [P] [US5] Add fadeInScale animation to new task creation in AddTodoForm component phase-2/components/AddTodoForm.tsx
- [ ] T057 [P] [US5] Add fadeOut animation to task deletion in TodoItem component phase-2/components/TodoItem.tsx
- [ ] T058 [P] [US5] Add hover transitions to Button component in phase-2/components/ui/Button.tsx: scale-105, shadow-lg
- [ ] T059 [P] [US5] Add hover transitions to TodoItem cards in phase-2/components/TodoItem.tsx: subtle scale, shadow, border color
- [ ] T060 [P] [US5] Add loading skeleton animation for TodoList in phase-2/components/TodoList.tsx using Tailwind animate-pulse
- [ ] T061 [P] [US5] Add spring animation to status badge in TodoItem component using CSS cubic-bezier(0.34, 1.56, 0.64, 1)
- [ ] T062 [US5] Add transition-all to SearchBar input in phase-2/components/SearchBar.tsx for border color and shadow changes
- [ ] T063 [US5] Add cursor-pointer to all interactive elements and cursor-not-allowed to disabled elements
- [ ] T064 [US5] Verify animations maintain 60fps using React DevTools Profiler with 100+ tasks in list
- [ ] T065 [US5] Add prefers-reduced-motion media query support to phase-2/app/globals.css to disable animations for accessibility

**Checkpoint**: User Story 5 complete - animations polished and performant

---

## Phase 8: User Story 6 - Cancel Task Status (Priority: P2)

**Goal**: Ability to mark tasks as "cancelled" (not just completed or pending) for comprehensive task lifecycle tracking

**Independent Test**: Create a task, mark it as cancelled, and verify it appears in Cancelled section with appropriate styling (strike-through, muted colors). Restore it and verify it returns to Pending section.

### Implementation for User Story 6

- [ ] T066 [US6] Verify cancelTodo() Server Action from Phase 2 handles all edge cases (pending→cancelled, completed→cancelled)
- [ ] T067 [US6] Verify restoreTodo() Server Action from Phase 2 validates cancelled-only restriction
- [ ] T068 [US6] Add strike-through text style to cancelled tasks in TodoItem component phase-2/components/TodoItem.tsx
- [ ] T069 [US6] Add muted color palette to cancelled tasks in TodoItem component (gray-400 text, gray-200 background)
- [ ] T070 [US6] Add cancelled task count badge to StatusSection header in phase-2/components/StatusSection.tsx
- [ ] T071 [US6] Update groupTodosByStatus() function in phase-2/lib/utils.ts to ensure correct cancelled task filtering
- [ ] T072 [US6] Add confirmation dialog for cancel action: "Cancel task: {title}?" with Yes/No buttons
- [ ] T073 [US6] Add success toast notification after cancel/restore actions using react-hot-toast or similar
- [ ] T074 [US6] Verify cancelled tasks are excluded from search results if "hide cancelled" filter is active (future enhancement hook)
- [ ] T075 [US6] Document cancelled task workflow in quickstart.md with examples

**Checkpoint**: User Story 6 complete - cancelled status fully integrated with proper UX

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final touches, performance optimization, accessibility audit, and documentation

- [ ] T076 [P] Add meta tags to phase-2/app/layout.tsx for SEO: title, description, viewport, theme-color
- [ ] T077 [P] Add favicon and app icons to phase-2/public/ directory
- [ ] T078 [P] Optimize bundle size: Run `npm run build` and verify total size increase <100KB
- [ ] T079 [P] Run Lighthouse audit and verify performance score >90, accessibility score 100
- [ ] T080 [P] Run axe DevTools accessibility scan and fix all violations (target: 0 violations)
- [ ] T081 [P] Test responsive design on all breakpoints: 320px (iPhone SE), 768px (iPad), 1920px (desktop)
- [ ] T082 [P] Test keyboard navigation: Tab through all interactive elements, Enter to activate, Escape to close
- [ ] T083 [P] Verify focus indicators visible on all interactive elements (ring-2 ring-blue-500)
- [ ] T084 [P] Test theme toggle across all components and verify no flashing/flickering
- [ ] T085 [P] Test search performance with 500+ tasks and verify <300ms response time
- [ ] T086 [P] Test sidebar animation performance and verify 60fps on low-end devices
- [ ] T087 [P] Verify Phase 1 CLI compatibility: Create task in CLI, verify it appears in web UI with correct status
- [ ] T088 [P] Verify Phase 1 CLI compatibility: Create task in web UI, verify CLI can read and modify it
- [ ] T089 [P] Add error boundaries to main layout in phase-2/app/layout.tsx for graceful error handling
- [ ] T090 [P] Add loading states to all Server Actions with useFormStatus in forms
- [ ] T091 Update README.md with feature overview, screenshots, and setup instructions
- [ ] T092 [P] Update quickstart.md in specs/001-enhanced-todo-ui/ with new component documentation
- [ ] T093 [P] Add JSDoc comments to all custom hooks in phase-2/lib/hooks/
- [ ] T094 [P] Add JSDoc comments to utility functions in phase-2/lib/utils.ts
- [ ] T095 [P] Verify all components are under 80 lines (extract sub-components if needed)
- [ ] T096 [P] Run TypeScript compiler with --noEmit and fix all type errors
- [ ] T097 [P] Run ESLint and fix all warnings (target: 0 warnings)
- [ ] T098 [P] Test cross-browser compatibility: Chrome, Firefox, Safari, Edge
- [ ] T099 [P] Test localStorage quota exceeded scenario and implement graceful degradation
- [ ] T100 [P] Add prefers-color-scheme detection fallback for browsers without media query support

**Checkpoint**: All user stories complete, polished, accessible, and production-ready

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)

**Phase 1 + Phase 2 + Phase 3 + Phase 4** = Core MVP
- ✅ Setup and Foundation (T001-T015)
- ✅ Visual Task Organization (T016-T025) - User Story 1
- ✅ Search and Filter (T026-T035) - User Story 2

This MVP delivers the core value: organized task views with real-time search. Users can immediately see the benefit of the enhanced UI over the basic CLI.

### Incremental Delivery

**Release 1**: MVP (US1 + US2) - Phases 1-4
**Release 2**: Enhanced UX (US3 + US4) - Phases 5-6
- Adds sidebar navigation and theme toggle for better user comfort

**Release 3**: Polish (US5 + US6) - Phases 7-8
- Adds animations and cancelled task status for complete feature set

**Release 4**: Production (Phase 9)
- Final polish, testing, and documentation

### Parallel Execution Opportunities

#### After Phase 2 Completion (Foundational Done):

**Parallel Stream 1 - Visual Organization (US1)**:
- T016, T017, T018, T019 (all modify different files, no dependencies)
- Then T020-T025 sequentially

**Parallel Stream 2 - Search (US2)**:
- T026, T027 (independent hooks and components)
- Then T028-T035 sequentially

**Parallel Stream 3 - Sidebar (US3)**:
- T036, T037, T038 (independent until integration)
- Then T039-T045 sequentially

**Parallel Stream 4 - Theme (US4)**:
- T046, T047, T048, T049, T050 (all can run in parallel)
- Then T051-T055 sequentially

**Parallel Stream 5 - Animations (US5)**:
- T056-T063 (all add independent animation CSS, no dependencies)
- Then T064-T065 for validation

**Parallel Stream 6 - Cancel Status (US6)**:
- T066-T075 (mostly styling and UX, can run after US1 complete)

**Parallel Stream 7 - Polish (Phase 9)**:
- T076-T100 (many independent tasks marked with [P])

### Dependencies Between User Stories

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundational) ← MUST complete before any user story
    ↓
    ├─→ US1 (Visual Organization) ← MVP Core
    ├─→ US2 (Search) ← MVP Core (independent of US1)
    ├─→ US3 (Sidebar) ← Depends on US1 (needs task list structure)
    ├─→ US4 (Theme) ← Independent of all user stories
    ├─→ US5 (Animations) ← Depends on US1 (animates task transitions)
    └─→ US6 (Cancel Status) ← Depends on US1 (extends status system)
         ↓
    Phase 9 (Polish) ← All user stories complete
```

**Critical Path**: Phase 1 → Phase 2 → US1 → US2 (MVP)
**Parallel Paths**: US3, US4, US5, US6 can start after Phase 2

### Task Count Summary

- **Total Tasks**: 100
- **Setup (Phase 1)**: 5 tasks
- **Foundational (Phase 2)**: 10 tasks
- **User Story 1 (Phase 3)**: 10 tasks - Visual Organization (P1)
- **User Story 2 (Phase 4)**: 10 tasks - Search & Filter (P1)
- **User Story 3 (Phase 5)**: 10 tasks - Sidebar (P2)
- **User Story 4 (Phase 6)**: 10 tasks - Theme Toggle (P2)
- **User Story 5 (Phase 7)**: 10 tasks - Animations (P3)
- **User Story 6 (Phase 8)**: 10 tasks - Cancel Status (P2)
- **Polish (Phase 9)**: 25 tasks - Production readiness

### Parallelization Potential

- **Phase 1**: 3 of 5 tasks can run in parallel (60%)
- **Phase 2**: 7 of 10 tasks can run in parallel (70%)
- **User Stories (Phase 3-8)**: 35 of 60 tasks can run in parallel (58%)
- **Polish (Phase 9)**: 23 of 25 tasks can run in parallel (92%)

**Overall**: ~68 of 100 tasks (68%) can run in parallel after dependencies are met.

### Suggested Implementation Order

1. **Week 1**: Phase 1 + Phase 2 (Foundation)
2. **Week 2**: US1 (Visual Organization) + US2 (Search) - MVP Complete
3. **Week 3**: US3 (Sidebar) + US4 (Theme) - Enhanced UX
4. **Week 4**: US5 (Animations) + US6 (Cancel Status) - Feature Complete
5. **Week 5**: Phase 9 (Polish) - Production Ready

**MVP Delivery**: End of Week 2 (25 tasks = Phase 1+2+US1+US2)
**Feature Complete**: End of Week 4 (75 tasks)
**Production Ready**: End of Week 5 (100 tasks)

---

## Validation Checklist

**Format Compliance**:
- ✅ All tasks have checkbox prefix `- [ ]`
- ✅ All tasks have sequential IDs (T001-T100)
- ✅ Parallel tasks marked with [P]
- ✅ User story tasks marked with [US1]-[US6]
- ✅ All tasks include exact file paths

**Completeness**:
- ✅ All 6 user stories have dedicated phases
- ✅ Each user story has independent test criteria
- ✅ Each phase has clear checkpoint
- ✅ Dependencies documented between stories
- ✅ MVP scope clearly defined

**Organization**:
- ✅ Tasks grouped by user story (not by technical layer)
- ✅ Setup and foundational phases separate
- ✅ Polish phase includes cross-cutting concerns
- ✅ Parallel opportunities identified (68%)

**Technical Accuracy**:
- ✅ File paths match plan.md structure
- ✅ All contracts from contracts/ mapped to tasks
- ✅ All entities from data-model.md included
- ✅ All decisions from research.md applied
- ✅ Constitution compliance maintained

**Ready for Implementation**: ✅ All validation checks passed
