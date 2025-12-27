# Quickstart Guide: Enhanced Todo UI

**Purpose**: Get developers up and running quickly with the enhanced Todo UI implementation

## Prerequisites

- Node.js 18+ (check: `node --version`)
- npm 9+ (check: `npm --version`)
- Git (check: `git --version`)
- Modern browser (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)

## Quick Setup (5 minutes)

```bash
# 1. Navigate to project directory
cd /mnt/g/hackathon-2/phase-2

# 2. Install dependencies (if not already done)
npm install

# 3. Start development server
npm run dev

# 4. Open browser
# Visit: http://localhost:3000
```

**Expected Result**: Todo app loads with existing CRUD functionality from Phase 1

---

## Project Structure Overview

```
phase-2/                      # Next.js 16.1.1 project root
├── app/
│   ├── layout.tsx            # Root layout with theme provider
│   ├── page.tsx              # Main page with search, sidebar, sections
│   ├── globals.css           # Tailwind + animations + theme variables
│   └── actions/
│       └── todos.ts          # Server Actions (CRUD + cancel/restore)
├── components/
│   ├── TodoList.tsx          # Renders StatusSection components
│   ├── TodoItem.tsx          # Interactive task with toggle/cancel/delete
│   ├── AddTodoForm.tsx       # Create new task form
│   ├── SearchBar.tsx         # [NEW] Search with debouncing
│   ├── ThemeToggle.tsx       # [NEW] Light/dark/system toggle
│   ├── Sidebar.tsx           # [NEW] Collapsible navigation
│   ├── StatusSection.tsx     # [NEW] Pending/completed/cancelled groups
│   └── ui/                   # Reusable UI primitives
│       ├── Button.tsx
│       └── Input.tsx
├── lib/
│   ├── types.ts              # TypeScript interfaces
│   ├── validation.ts         # Zod schemas
│   ├── storage.ts            # File I/O (~/.todo-cli/tasks.json)
│   ├── utils.ts              # Helper functions
│   └── hooks/                # [NEW] Custom hooks directory
│       ├── useLocalStorage.ts   # localStorage sync
│       ├── useDebounce.ts       # Debounce utility
│       ├── useMediaQuery.ts     # Responsive queries
│       ├── useSearch.ts         # Search state + filtering
│       ├── useTheme.ts          # Theme management
│       └── useSidebar.ts        # Sidebar state
├── public/                   # Static assets
├── package.json              # Dependencies
├── tsconfig.json             # TypeScript config (strict mode)
├── tailwind.config.ts        # Tailwind v4 config
└── postcss.config.mjs        # PostCSS config
```

---

## Development Workflow

### 1. Create a New Component

```bash
# Create file in components/ directory
touch components/MyComponent.tsx
```

**Template**:
```typescript
// components/MyComponent.tsx
'use client'  // If component needs interactivity

import { useState } from 'react'

interface MyComponentProps {
  title: string
}

export function MyComponent({ title }: MyComponentProps) {
  return (
    <div className="p-4 bg-white dark:bg-gray-900">
      <h2 className="text-xl font-bold">{title}</h2>
    </div>
  )
}
```

**Best Practices**:
- Server Components by default (no `'use client'`)
- Client Components only for interactivity (forms, toggles, animations)
- Components under 80 lines (extract sub-components if longer)
- Use Tailwind classes exclusively (no inline styles)

---

### 2. Add a New Server Action

```typescript
// app/actions/todos.ts

export async function myNewAction(id: number): Promise<ActionResult<Todo>> {
  'use server'  // Server Action directive

  try {
    const storage = readStorage()
    const task = storage.tasks.find(t => t.id === id)

    if (!task) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      }
    }

    // Perform action...
    task.lastModified = new Date().toISOString()

    writeStorage(storage)
    revalidatePath('/')

    return { success: true, data: deserializeTodo(task) }
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Action failed: ${error}`
      }
    }
  }
}
```

**Checklist**:
- [ ] Add `'use server'` directive
- [ ] Validate inputs with Zod
- [ ] Handle not-found errors
- [ ] Update `lastModified` timestamp
- [ ] Call `revalidatePath('/')` to refresh UI
- [ ] Return `ActionResult<T>` type

---

### 3. Create a Custom Hook

```typescript
// lib/hooks/useMyHook.ts

import { useState, useEffect } from 'react'

export function useMyHook(initialValue: string) {
  const [value, setValue] = useState(initialValue)

  useEffect(() => {
    // Side effects...
  }, [value])

  return { value, setValue }
}
```

**Testing**:
```typescript
// lib/hooks/__tests__/useMyHook.test.ts
import { renderHook, act } from '@testing-library/react'
import { useMyHook } from '../useMyHook'

test('updates value', () => {
  const { result } = renderHook(() => useMyHook('initial'))

  act(() => {
    result.current.setValue('updated')
  })

  expect(result.current.value).toBe('updated')
})
```

---

### 4. Test Animations (60fps Requirement)

```typescript
// Open React DevTools Profiler
// 1. Record interaction (toggle task, search, theme change)
// 2. Check "Flamegraph" tab
// 3. Verify render time < 16ms (60fps = 16.67ms per frame)

// Alternative: Chrome DevTools Performance
// 1. Start recording (Cmd+E)
// 2. Perform interaction
// 3. Stop recording
// 4. Check "Main" thread for dropped frames
```

**Performance Checklist**:
- [ ] All animations use CSS (not JavaScript)
- [ ] No layout thrashing (batch DOM reads/writes)
- [ ] Use `useMemo` for expensive computations
- [ ] Use `useCallback` for stable function references
- [ ] Debounce rapid inputs (search, resize)

---

### 5. Test Accessibility

```bash
# Install axe DevTools extension
# Chrome: https://chrome.google.com/webstore (search "axe DevTools")
# Firefox: https://addons.mozilla.org (search "axe DevTools")

# Run automated scan
# 1. Open DevTools
# 2. Go to "axe DevTools" tab
# 3. Click "Scan ALL of my page"
# 4. Fix all "Violations" (none allowed)
# 5. Review "Needs Review" items
```

**Accessibility Checklist**:
- [ ] All interactive elements have ARIA labels
- [ ] Color contrast meets WCAG 2.1 AA (4.5:1 for text)
- [ ] Keyboard navigation works (Tab, Enter, Escape)
- [ ] Focus indicators visible on all elements
- [ ] Screen reader announces status changes
- [ ] Form errors are announced to assistive tech

---

### 6. Test Responsive Design

```bash
# Viewport breakpoints to test:
# - 320px (iPhone SE)
# - 375px (iPhone 12/13)
# - 768px (iPad portrait - sidebar breakpoint)
# - 1024px (iPad landscape)
# - 1920px (Desktop FHD)

# Chrome DevTools Device Toolbar (Cmd+Shift+M)
# 1. Toggle device toolbar
# 2. Select preset devices OR
# 3. Use "Responsive" mode and drag to test breakpoints
```

**Responsive Checklist**:
- [ ] Sidebar auto-closes on mobile (<768px)
- [ ] No horizontal scrolling at any viewport width
- [ ] Touch targets >= 44x44px (mobile)
- [ ] Text readable without zoom (16px+ body text)
- [ ] Forms usable on mobile (large inputs, spacing)

---

## Common Development Tasks

### Add Animation Keyframe

```css
/* app/globals.css */

@keyframes myAnimation {
  from {
    transform: translateY(-10px);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

.my-element {
  animation: myAnimation 300ms ease-in-out;
}
```

### Add Theme Color

```css
/* app/globals.css */

:root {
  --my-custom-color: #3b82f6;
}

.dark {
  --my-custom-color: #60a5fa;
}
```

```typescript
// Use in component
<div className="bg-[var(--my-custom-color)]">
  Themed content
</div>
```

### Filter Todos by Status

```typescript
function getCompletedTodos(todos: Todo[]): Todo[] {
  return todos.filter(t => t.status === 'completed')
}

function groupByStatus(todos: Todo[]): GroupedTodos {
  return {
    pending: todos.filter(t => t.status === 'pending'),
    completed: todos.filter(t => t.status === 'completed'),
    cancelled: todos.filter(t => t.status === 'cancelled')
  }
}
```

---

## Testing

### Run All Tests

```bash
npm run test           # Run unit tests
npm run test:watch     # Run in watch mode
npm run test:coverage  # Generate coverage report
```

### Run Type Checking

```bash
npm run type-check     # tsc --noEmit
```

### Run Linter

```bash
npm run lint           # ESLint
npm run lint:fix       # Auto-fix issues
```

### Run Build

```bash
npm run build          # Production build
```

**Build Checklist**:
- [ ] TypeScript compilation passes (no errors)
- [ ] ESLint passes (0 warnings, 0 errors)
- [ ] Build completes without errors
- [ ] Bundle size acceptable (<100KB increase)
- [ ] Lighthouse score >90

---

## Debugging Tips

### Dev Server Not Starting

```bash
# Check if port 3000 is in use
lsof -i :3000

# Kill process using port
kill -9 <PID>

# Or use different port
npm run dev -- --port 3001
```

### Styles Not Updating

```bash
# Clear Next.js cache
rm -rf .next

# Restart dev server
npm run dev
```

### localStorage Not Persisting

```typescript
// Check if localStorage available (Safari private mode)
function isLocalStorageAvailable(): boolean {
  try {
    const test = '__test__'
    localStorage.setItem(test, test)
    localStorage.removeItem(test)
    return true
  } catch {
    return false
  }
}
```

### Theme Not Applying

```typescript
// Check if dark class added to <html>
console.log(document.documentElement.classList.contains('dark'))

// Force refresh theme
document.documentElement.classList.toggle('dark', true)  // Force dark
document.documentElement.classList.toggle('dark', false) // Force light
```

---

## Useful Commands

```bash
# Development
npm run dev              # Start dev server (localhost:3000)
npm run build            # Production build
npm run start            # Start production server
npm run lint             # Run ESLint
npm run type-check       # Run TypeScript compiler

# Testing
npm run test             # Run unit tests
npm run test:watch       # Watch mode
npm run test:coverage    # Coverage report

# Utilities
npm run format           # Format code (Prettier)
npm run clean            # Remove .next and node_modules
npm install              # Reinstall dependencies
```

---

## Key Files to Understand

### 1. app/actions/todos.ts
**Purpose**: All Server Actions (CRUD operations + status changes)
**Read First**: Understand `ActionResult` pattern and error handling

### 2. lib/types.ts
**Purpose**: TypeScript interfaces for entire application
**Read First**: Understand `Todo`, `TaskStatus`, and `ActionResult` types

### 3. lib/hooks/useSearch.ts
**Purpose**: Search state management with debouncing
**Read First**: Understand debounce pattern and filtering logic

### 4. lib/hooks/useTheme.ts
**Purpose**: Theme toggle with system preference detection
**Read First**: Understand localStorage sync and media query integration

### 5. app/globals.css
**Purpose**: Global styles, animations, theme variables
**Read First**: Understand CSS custom properties and keyframe animations

---

## Next Steps

1. **Implement Enhanced Features**: Follow `/sp.tasks` output for step-by-step implementation
2. **Test Each Feature**: Use checklist in each task for validation
3. **Review Constitution**: Ensure compliance with Phase 2 principles
4. **Run Performance Tests**: Verify 60fps animations and <300ms interactions
5. **Test Accessibility**: Scan with axe DevTools and fix all violations
6. **Test Responsive**: Verify all breakpoints (320px to 1920px)
7. **Test Cross-Browser**: Chrome, Firefox, Safari, Edge
8. **Create PR**: Once all tasks complete and tests pass

---

## Getting Help

- **Spec**: Read `specs/001-enhanced-todo-ui/spec.md` for requirements
- **Plan**: Read `specs/001-enhanced-todo-ui/plan.md` for architecture
- **Research**: Read `specs/001-enhanced-todo-ui/research.md` for technical decisions
- **Data Model**: Read `specs/001-enhanced-todo-ui/data-model.md` for entities
- **Contracts**: Read `specs/001-enhanced-todo-ui/contracts/` for APIs and types
- **Constitution**: Read `.specify/memory/constitution.md` for principles

**Questions?** Review these documents first, then consult with the team.
