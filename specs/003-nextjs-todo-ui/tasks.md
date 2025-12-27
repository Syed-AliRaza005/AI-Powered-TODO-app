# Tasks: Next.js Todo Web UI

**Input**: Design documents from `/specs/003-nextjs-todo-ui/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/server-actions.md, research.md, quickstart.md

**Tests**: NOT included - tests are optional and not requested in specification

**Organization**: Tasks are grouped by user story (P1-P5) to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Initialize Next.js 14 project with TypeScript in phase-2/ directory
- [ ] T002 [P] Install dependencies: next, react, react-dom, zod, lucide-react
- [ ] T003 [P] Install dev dependencies: typescript, tailwindcss, postcss, autoprefixer, @types packages
- [ ] T004 [P] Configure TypeScript with strict mode in phase-2/tsconfig.json
- [ ] T005 [P] Configure Tailwind CSS in phase-2/tailwind.config.ts with Glassmorphism theme and dark mode
- [ ] T006 [P] Setup PostCSS configuration in phase-2/postcss.config.js
- [ ] T007 [P] Create globals.css with Tailwind directives in phase-2/app/globals.css
- [ ] T008 Create base directory structure: app/, components/, lib/, public/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T009 Create Todo TypeScript interface in phase-2/lib/types.ts
- [ ] T010 [P] Create ActionResult type wrapper in phase-2/lib/types.ts
- [ ] T011 [P] Create TodoFormData and TodoUpdateData types in phase-2/lib/types.ts
- [ ] T012 Create todoSchema Zod validation in phase-2/lib/validation.ts with title trim and non-empty rules
- [ ] T013 [P] Create todoUpdateSchema Zod validation in phase-2/lib/validation.ts for partial updates
- [ ] T014 Create getStoragePath helper function in phase-2/lib/storage.ts to resolve ~/.todo-cli/tasks.json
- [ ] T015 Create readStorage function in phase-2/lib/storage.ts with JSON parsing and snake_case to camelCase conversion
- [ ] T016 Create writeStorage function in phase-2/lib/storage.ts with atomic writes (temp file + rename) and camelCase to snake_case conversion
- [ ] T017 [P] Create utility functions (formatDate, cn classnames helper) in phase-2/lib/utils.ts
- [ ] T018 Create root layout component in phase-2/app/layout.tsx with Tailwind imports and metadata
- [ ] T019 [P] Create reusable Button component with variants in phase-2/components/ui/Button.tsx (<80 lines)
- [ ] T020 [P] Create reusable Input component with error states in phase-2/components/ui/Input.tsx (<80 lines)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View and Browse Todos (Priority: P1) 🎯 MVP

**Goal**: Users can open the web app and see all their todo tasks in a clean, organized interface

**Independent Test**: Open app URL, verify all tasks display with proper formatting, status indicators, and responsive layout across devices

### Implementation for User Story 1

- [ ] T021 [US1] Create getTodos Server Action in phase-2/app/actions/todos.ts to read and return all todos sorted by ID
- [ ] T022 [US1] Add error handling to getTodos for storage failures and corrupted JSON (backup + fresh start pattern)
- [ ] T023 [US1] Create main page Server Component in phase-2/app/page.tsx that calls getTodos and renders TodoList
- [ ] T024 [US1] Create TodoList Server Component in phase-2/components/TodoList.tsx to map todos to TodoItem components (<80 lines)
- [ ] T025 [US1] Create EmptyState component in phase-2/components/EmptyState.tsx for zero tasks scenario with encouragement message (<80 lines)
- [ ] T026 [US1] Create TodoItem Client Component in phase-2/components/TodoItem.tsx with basic display (checkbox icon, title, description, date) (<80 lines)
- [ ] T027 [US1] Add responsive Tailwind styles to TodoList for mobile (320px+), tablet, and desktop layouts
- [ ] T028 [US1] Add visual indicators to TodoItem: checkmark icon for completed, empty circle for incomplete using lucide-react icons
- [ ] T029 [US1] Add strikethrough text and color styling for completed tasks in TodoItem
- [ ] T030 [US1] Format createdAt timestamp to human-readable date using formatDate utility in TodoItem
- [ ] T031 [US1] Add loading.tsx in phase-2/app/ for Suspense loading state
- [ ] T032 [US1] Add error.tsx in phase-2/app/ for error boundary handling

**Checkpoint**: At this point, User Story 1 (View Todos) should be fully functional and testable independently

---

## Phase 4: User Story 2 - Create New Todos (Priority: P2)

**Goal**: Users can quickly add new todo tasks through a simple form interface without page refreshes

**Independent Test**: Fill out add task form with title and optional description, submit, verify new task appears instantly in list without page reload

### Implementation for User Story 2

- [ ] T033 [US2] Create addTodo Server Action in phase-2/app/actions/todos.ts with FormData input and Zod validation
- [ ] T034 [US2] Implement title validation in addTodo (trim, non-empty check) using todoSchema
- [ ] T035 [US2] Implement ID auto-increment logic in addTodo by reading next_id from storage
- [ ] T036 [US2] Add createdAt timestamp generation (ISO 8601 format) in addTodo
- [ ] T037 [US2] Implement atomic file write in addTodo to append new todo and increment next_id
- [ ] T038 [US2] Add error handling in addTodo for ValidationError (empty title) and StorageError (file write failure)
- [ ] T039 [US2] Create AddTodoForm Client Component in phase-2/components/AddTodoForm.tsx with title and description inputs (<80 lines)
- [ ] T040 [US2] Implement useFormStatus hook in AddTodoForm for loading indicator on submit button
- [ ] T041 [US2] Add form validation error display in AddTodoForm for "Title cannot be empty" message
- [ ] T042 [US2] Implement form clear after successful submission in AddTodoForm
- [ ] T043 [US2] Add revalidatePath('/') call in addTodo Server Action to refresh todo list
- [ ] T044 [US2] Integrate AddTodoForm into main page above TodoList in phase-2/app/page.tsx
- [ ] T045 [US2] Style AddTodoForm with Tailwind: mobile-first responsive, Glassmorphism theme, proper spacing

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently (MVP complete!)

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P3)

**Goal**: Users can mark tasks as complete or incomplete with a single click, with instant visual feedback

**Independent Test**: Click checkbox next to any task, verify it instantly toggles between completed/incomplete with visual changes before server confirmation

### Implementation for User Story 3

- [ ] T046 [US3] Create toggleTodo Server Action in phase-2/app/actions/todos.ts accepting task ID
- [ ] T047 [US3] Implement toggle logic in toggleTodo to flip is_completed boolean
- [ ] T048 [US3] Add TaskNotFoundError handling in toggleTodo for non-existent IDs
- [ ] T049 [US3] Add atomic file write in toggleTodo to persist toggled state
- [ ] T050 [US3] Implement useOptimistic hook in TodoItem for instant UI update before server confirmation
- [ ] T051 [US3] Add onClick handler to checkbox in TodoItem that calls optimistic update then toggleTodo Server Action
- [ ] T052 [US3] Implement automatic revert in TodoItem when toggleTodo Server Action fails (useOptimistic handles this)
- [ ] T053 [US3] Add Toast notification component in phase-2/components/ui/Toast.tsx for error messages (<80 lines)
- [ ] T054 [US3] Display error toast in TodoItem when toggle fails with server error message
- [ ] T055 [US3] Add revalidatePath('/') call in toggleTodo Server Action to sync state
- [ ] T056 [US3] Ensure checkbox remains keyboard accessible with Tab/Enter/Space support in TodoItem

**Checkpoint**: All three user stories (View, Create, Toggle) should now work independently

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Users can permanently remove tasks with confirmation to prevent accidents

**Independent Test**: Click delete button on task, confirm deletion in dialog, verify task disappears instantly from list

### Implementation for User Story 4

- [ ] T057 [US4] Create deleteTodo Server Action in phase-2/app/actions/todos.ts accepting task ID
- [ ] T058 [US4] Implement delete logic in deleteTodo to remove task from storage array
- [ ] T059 [US4] Add TaskNotFoundError handling in deleteTodo for non-existent IDs
- [ ] T060 [US4] Add atomic file write in deleteTodo to persist deletion
- [ ] T061 [US4] Create Dialog confirmation component in phase-2/components/ui/Dialog.tsx with confirm/cancel buttons (<80 lines)
- [ ] T062 [US4] Add delete button with Trash2 icon from lucide-react to TodoItem
- [ ] T063 [US4] Implement confirmation dialog trigger on delete button click in TodoItem
- [ ] T064 [US4] Add useOptimistic pattern to TodoItem for instant removal on confirm (before server confirmation)
- [ ] T065 [US4] Implement automatic revert in TodoItem when deleteTodo Server Action fails
- [ ] T066 [US4] Display error toast in TodoItem when delete fails with server error message
- [ ] T067 [US4] Add revalidatePath('/') call in deleteTodo Server Action
- [ ] T068 [US4] Ensure delete button is keyboard accessible (Tab + Enter) with proper ARIA label "Delete task #[id]"

**Checkpoint**: All four user stories (View, Create, Toggle, Delete) should now work independently

---

## Phase 7: User Story 5 - Edit Todo Details (Priority: P5)

**Goal**: Users can update title and description of existing tasks to keep information current

**Independent Test**: Click edit button on task, modify title or description, save changes, verify updated information displays correctly

### Implementation for User Story 5

- [ ] T069 [US5] Create updateTodo Server Action in phase-2/app/actions/todos.ts accepting task ID and FormData
- [ ] T070 [US5] Implement partial update logic in updateTodo (only update provided fields: title, description)
- [ ] T071 [US5] Add title validation in updateTodo using todoUpdateSchema (trim, non-empty if provided)
- [ ] T072 [US5] Add TaskNotFoundError handling in updateTodo for non-existent IDs
- [ ] T073 [US5] Add ValidationError handling in updateTodo for empty title if provided
- [ ] T074 [US5] Add atomic file write in updateTodo to persist changes
- [ ] T075 [US5] Add edit mode state management to TodoItem (isEditing boolean)
- [ ] T076 [US5] Create inline edit form in TodoItem with pre-filled title and description inputs
- [ ] T077 [US5] Add edit button with Edit3 or Pencil icon from lucide-react to TodoItem
- [ ] T078 [US5] Implement edit button click handler to enter edit mode in TodoItem
- [ ] T079 [US5] Add save button in edit mode that submits form to updateTodo Server Action
- [ ] T080 [US5] Add cancel button in edit mode that exits edit mode without saving changes
- [ ] T081 [US5] Display validation errors in inline edit form for empty title
- [ ] T082 [US5] Display error toast when updateTodo Server Action fails
- [ ] T083 [US5] Add revalidatePath('/') call in updateTodo Server Action
- [ ] T084 [US5] Ensure edit/save/cancel buttons are keyboard accessible with proper ARIA labels
- [ ] T085 [US5] Check TodoItem component size and extract edit form to TodoEditForm component if exceeding 80 lines

**Checkpoint**: All five user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T086 [P] Add dark mode toggle in root layout (optional enhancement using Tailwind dark: variant)
- [ ] T087 [P] Optimize Tailwind purge configuration to minimize CSS bundle size
- [ ] T088 [P] Add meta tags for SEO in root layout (title, description, og:tags)
- [ ] T089 [P] Test keyboard navigation flow across all components (Tab, Enter, Space, Escape)
- [ ] T090 [P] Verify ARIA labels on all interactive elements match specification (FR-013)
- [ ] T091 [P] Test responsive layout on mobile (320px), tablet (768px), and desktop (1024px+)
- [ ] T092 [P] Verify Phase 1 CLI compatibility: create task in CLI, verify appears in web UI
- [ ] T093 [P] Verify Phase 1 CLI compatibility: create task in web UI, verify appears in CLI
- [ ] T094 [P] Test performance with 1000+ tasks (smooth scrolling, no lag)
- [ ] T095 [P] Add README.md in phase-2/ with setup instructions and quickstart guide
- [ ] T096 [P] Run TypeScript type checking (tsc --noEmit) and fix any errors
- [ ] T097 [P] Run ESLint and fix warnings to achieve zero-warning build
- [ ] T098 [P] Verify all components are under 80 lines per Constitution Principle XV
- [ ] T099 [P] Document any intentional deviations from Constitution in code comments with justification
- [ ] T100 [P] Create production build (npm run build) and verify no build errors

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1) - View Todos**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2) - Create Todos**: Can start after Foundational (Phase 2) - No dependencies on US1, but complements it for MVP
- **User Story 3 (P3) - Toggle**: Can start after Foundational (Phase 2) - No dependencies on US1/US2, but requires todos to exist
- **User Story 4 (P4) - Delete**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P5) - Edit**: Can start after Foundational (Phase 2) - No dependencies on other stories

**Key Insight**: All user stories are independently implementable after Foundational phase! This enables maximum parallel development.

### Within Each User Story

**User Story 1 (View)**:
- T021 (getTodos Server Action) must complete before T023 (page.tsx uses it)
- T024 (TodoList) must complete before T026 (TodoItem rendered by TodoList)
- All other tasks in US1 can run in parallel with these

**User Story 2 (Create)**:
- T033 (addTodo Server Action) must complete before T039 (AddTodoForm calls it)
- T019-T020 (Button/Input components from Foundational) must exist before T039 (AddTodoForm uses them)
- T039-T043 (AddTodoForm implementation) are sequential
- T044-T045 (integration and styling) depend on T039 completion

**User Story 3 (Toggle)**:
- T046 (toggleTodo Server Action) must complete before T050 (TodoItem uses it)
- T053 (Toast component) must complete before T054 (TodoItem shows toast)
- T050-T052 (useOptimistic implementation) are sequential within TodoItem

**User Story 4 (Delete)**:
- T057 (deleteTodo Server Action) must complete before T063 (TodoItem calls it)
- T061 (Dialog component) must complete before T063 (TodoItem uses dialog)
- T062-T068 (TodoItem delete feature) are mostly sequential

**User Story 5 (Edit)**:
- T069 (updateTodo Server Action) must complete before T075 (TodoItem uses it)
- T075-T085 (TodoItem edit mode) are mostly sequential
- T085 (refactor check) happens last

### Parallel Opportunities

**Within Setup (Phase 1)**:
- T002-T003 (install dependencies) can run in parallel
- T004-T007 (config files) can run in parallel
- T008 (directory structure) depends on T001

**Within Foundational (Phase 2)**:
- T009-T011 (types) can run in parallel
- T012-T013 (validation) can run in parallel
- T014-T016 (storage) are sequential
- T017 (utils) can run in parallel with storage
- T018 (layout) can run in parallel with others
- T019-T020 (UI components) can run in parallel

**Across User Stories** (after Foundational complete):
- ALL user stories (US1-US5) can be developed in parallel by different developers
- Example: Developer A on US1, Developer B on US2, Developer C on US3 simultaneously

**Within Polish (Phase 8)**:
- ALL tasks (T086-T100) can run in parallel except:
  - T096-T097 (type check/lint) should run after code complete
  - T098 (component size check) should run after code complete
  - T100 (production build) should run last

---

## Parallel Example: User Story 1 (View Todos)

```bash
# After Foundational phase complete, launch US1 tasks in parallel:

# Parallel track 1: Server Action
Task: T021 - Create getTodos Server Action in phase-2/app/actions/todos.ts
Task: T022 - Add error handling to getTodos

# Parallel track 2: Empty State
Task: T025 - Create EmptyState component in phase-2/components/EmptyState.tsx

# Parallel track 3: UI Components (depends on T021 completing)
Task: T023 - Create main page in phase-2/app/page.tsx (needs getTodos)
Task: T024 - Create TodoList in phase-2/components/TodoList.tsx
Task: T026 - Create TodoItem in phase-2/components/TodoItem.tsx

# Parallel track 4: Styling (can start anytime after components exist)
Task: T027 - Add responsive styles to TodoList
Task: T028 - Add visual indicators to TodoItem
Task: T029 - Add completed styling to TodoItem
Task: T030 - Format timestamps in TodoItem

# Parallel track 5: Error handling
Task: T031 - Add loading.tsx
Task: T032 - Add error.tsx
```

---

## Implementation Strategy

### MVP First (User Story 1 + 2 Only)

**Goal**: Deliver minimum viable product with essential functionality

1. Complete Phase 1: Setup (T001-T008)
2. Complete Phase 2: Foundational (T009-T020) - CRITICAL blocking phase
3. Complete Phase 3: User Story 1 (T021-T032) - View todos
4. Complete Phase 4: User Story 2 (T033-T045) - Create todos
5. **STOP and VALIDATE**: Test US1 + US2 independently
   - Can view existing todos from Phase 1 CLI
   - Can create new todos in web UI
   - Todos appear instantly with proper formatting
   - Mobile responsive (320px+)
   - Keyboard accessible
6. Deploy/demo MVP to users

**MVP Delivers**: Users can view and create todos in a modern web interface (2 of 5 user stories)

### Incremental Delivery (Recommended)

**Goal**: Deliver value incrementally, testing each story independently

1. **Foundation** (Phases 1-2): Setup + Foundational → All infrastructure ready
2. **Increment 1 - MVP** (Phases 3-4): View + Create → Deploy/Demo (basic todo app works!)
3. **Increment 2** (Phase 5): Add Toggle → Deploy/Demo (can mark tasks complete)
4. **Increment 3** (Phase 6): Add Delete → Deploy/Demo (can remove tasks)
5. **Increment 4** (Phase 7): Add Edit → Deploy/Demo (full CRUD complete)
6. **Increment 5** (Phase 8): Polish → Deploy/Demo (production-ready)

**Benefits**:
- User feedback after each increment
- Each increment adds value without breaking previous features
- Can stop at any increment if priorities change
- Reduces risk by validating assumptions early

### Parallel Team Strategy

**Goal**: Maximize team throughput with independent work streams

**Prerequisites** (sequential):
1. Complete Phase 1: Setup (1 developer, ~2 hours)
2. Complete Phase 2: Foundational (1-2 developers, ~4 hours)

**Parallel Implementation** (after Foundational complete):
- **Developer A**: User Story 1 - View Todos (Phase 3: T021-T032)
- **Developer B**: User Story 2 - Create Todos (Phase 4: T033-T045)
- **Developer C**: User Story 3 - Toggle (Phase 5: T046-T056)
- **Developer D**: User Story 4 - Delete (Phase 6: T057-T068)
- **Developer E**: User Story 5 - Edit (Phase 7: T069-T085)

**Integration**:
- Each developer works in their own component files (no merge conflicts)
- All share common infrastructure from Foundational phase
- Each story independently testable
- Merge to main when story complete and tested

**Timeline Estimate** (with 3 developers after Foundational):
- Week 1: US1 + US2 + US3 in parallel → MVP+ deployed
- Week 2: US4 + US5 + Polish in parallel → Full feature complete

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability (US1-US5)
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Task Count Summary

- **Total Tasks**: 100
- **Setup (Phase 1)**: 8 tasks
- **Foundational (Phase 2)**: 12 tasks (blocking)
- **User Story 1 (Phase 3)**: 12 tasks - View Todos
- **User Story 2 (Phase 4)**: 13 tasks - Create Todos
- **User Story 3 (Phase 5)**: 11 tasks - Toggle Completion
- **User Story 4 (Phase 6)**: 12 tasks - Delete Todos
- **User Story 5 (Phase 7)**: 17 tasks - Edit Todos
- **Polish (Phase 8)**: 15 tasks

**Parallel Opportunities**: 35 tasks marked with [P] can run in parallel
**Independent Stories**: All 5 user stories can be developed in parallel after Foundational phase

**MVP Scope** (Recommended): Phases 1-4 (T001-T045) = 45 tasks → View + Create todos functional
