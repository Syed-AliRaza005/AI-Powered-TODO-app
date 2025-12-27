# Quickstart Guide: Next.js Todo Web UI

**Feature**: 003-nextjs-todo-ui
**Target**: Developers implementing the Next.js web interface for Phase 1 CLI
**Prerequisites**: Node.js 18+, npm/yarn/pnpm, familiarity with React and Next.js

## Quick Setup (5 minutes)

```bash
# 1. Navigate to phase-2 directory
cd phase-2

# 2. Install dependencies
npm install
# or: pnpm install
# or: yarn install

# 3. Run development server
npm run dev

# 4. Open browser
# Navigate to http://localhost:3000
```

##  Project Structure

```
phase-2/
├── app/
│   ├── layout.tsx           # Root layout with Tailwind setup
│   ├── page.tsx             # Main todo page (Server Component)
│   ├── globals.css          # Tailwind directives
│   └── actions/
│       └── todos.ts         # Server Actions (CRUD operations)
├── components/
│   ├── TodoList.tsx         # Server Component - fetches & displays todos
│   ├── TodoItem.tsx         # Client Component - interactive todo row
│   ├── AddTodoForm.tsx      # Client Component - create todo form
│   └── ui/
│       ├── Button.tsx       # Reusable button component
│       └── Input.tsx        # Reusable input component
├── lib/
│   ├── types.ts             # TypeScript interfaces (Todo, etc.)
│   ├── validation.ts        # Zod schemas (todoSchema, etc.)
│   └── storage.ts           # File I/O helpers (read/write JSON)
├── public/                  # Static assets (if any)
├── package.json
├── tsconfig.json            # TypeScript config (strict mode)
├── tailwind.config.ts       # Tailwind configuration
├── next.config.js           # Next.js configuration
└── .eslintrc.json           # ESLint configuration
```

## Technology Stack

| Category | Technology | Version | Purpose |
|----------|------------|---------|---------|
| Framework | Next.js | 14.x | App Router, Server Components, Server Actions |
| Language | TypeScript | 5.x | Type safety (strict mode) |
| Styling | Tailwind CSS | 3.x | Utility-first CSS, responsive design |
| Icons | lucide-react | Latest | Tree-shakeable icon library |
| Validation | Zod | 3.x | Runtime validation + type inference |
| Runtime | Node.js | 18+ | Server-side execution |

## Development Workflow

### 1. Implementation Order

Follow user story priorities (P1 → P2 → P3 → P4 → P5):

1. **P1 - View Todos** (MVP Foundation)
   - Set up Next.js project
   - Create `lib/storage.ts` (read/write JSON)
   - Create `lib/types.ts` (Todo interface)
   - Create `app/actions/todos.ts` with `getTodos()`
   - Create `app/page.tsx` (Server Component)
   - Create `components/TodoList.tsx` (Server Component)
   - Style with Tailwind (responsive, clean design)

2. **P2 - Create Todos** (Core Interaction)
   - Create `lib/validation.ts` (Zod schemas)
   - Add `addTodo()` to `app/actions/todos.ts`
   - Create `components/AddTodoForm.tsx` (Client Component with useFormStatus)
   - Implement form validation and error display

3. **P3 - Toggle Completion** (Primary Action)
   - Add `toggleTodo()` to `app/actions/todos.ts`
   - Update `components/TodoItem.tsx` (Client Component with useOptimistic)
   - Implement optimistic toggle with error revert

4. **P4 - Delete Todos**
   - Add `deleteTodo()` to `app/actions/todos.ts`
   - Add delete button to `TodoItem.tsx` with confirmation dialog
   - Implement optimistic delete with error revert

5. **P5 - Edit Todos**
   - Add `updateTodo()` to `app/actions/todos.ts`
   - Add edit mode to `TodoItem.tsx` or create `TodoEditForm.tsx`
   - Implement inline editing with validation

### 2. Component Development Pattern

```typescript
// Server Component (default - no 'use client')
// app/page.tsx or components/TodoList.tsx
import { getTodos } from '@/app/actions/todos';

export default async function TodoList() {
  const result = await getTodos();

  if (!result.success) {
    return <div>Error loading todos</div>;
  }

  return (
    <div>
      {result.data.map(todo => (
        <TodoItem key={todo.id} todo={todo} />
      ))}
    </div>
  );
}
```

```typescript
// Client Component (interactive - requires 'use client')
// components/TodoItem.tsx
'use client';

import { useOptimistic } from 'react';
import { toggleTodo } from '@/app/actions/todos';

export function TodoItem({ todo }) {
  const [optimisticTodo, setOptimisticTodo] = useOptimistic(todo);

  async function handleToggle() {
    // Instant UI update
    setOptimisticTodo({ ...todo, isCompleted: !todo.isCompleted });

    // Server update
    const result = await toggleTodo(todo.id);

    if (!result.success) {
      // Automatic revert + error message
      console.error(result.error.message);
    }
  }

  return (
    <div>
      <input
        type="checkbox"
        checked={optimisticTodo.isCompleted}
        onChange={handleToggle}
      />
      <span className={optimisticTodo.isCompleted ? 'line-through' : ''}>
        {optimisticTodo.title}
      </span>
    </div>
  );
}
```

### 3. Storage Implementation

```typescript
// lib/storage.ts
import fs from 'fs';
import path from 'path';
import os from 'os';

interface TodoStorage {
  next_id: number;
  tasks: Array<{
    id: number;
    title: string;
    description: string;
    is_completed: boolean;
    created_at: string;
  }>;
}

function getStoragePath(): string {
  const homeDir = os.homedir();
  const storageDir = path.join(homeDir, '.todo-cli');

  // Ensure directory exists
  if (!fs.existsSync(storageDir)) {
    fs.mkdirSync(storageDir, { recursive: true });
  }

  return path.join(storageDir, 'tasks.json');
}

export function readStorage(): TodoStorage {
  const filePath = getStoragePath();

  try {
    if (!fs.existsSync(filePath)) {
      return { next_id: 1, tasks: [] };
    }

    const content = fs.readFileSync(filePath, 'utf-8');
    return JSON.parse(content);

  } catch (error) {
    // Corrupted file - backup and start fresh
    if (fs.existsSync(filePath)) {
      const backupPath = filePath.replace('.json', '.backup');
      fs.renameSync(filePath, backupPath);
      console.warn(`Corrupted storage backed up to ${backupPath}`);
    }
    return { next_id: 1, tasks: [] };
  }
}

export function writeStorage(storage: TodoStorage): void {
  const filePath = getStoragePath();
  const tempPath = filePath.replace('.json', '.tmp');

  // Atomic write: write to temp file then rename
  fs.writeFileSync(tempPath, JSON.stringify(storage, null, 2), 'utf-8');
  fs.renameSync(tempPath, filePath);
}
```

## Testing

### Unit Tests (Jest + React Testing Library)

```bash
# Install test dependencies
npm install --save-dev jest @testing-library/react @testing-library/jest-dom

# Run tests
npm test

# Run with coverage
npm test -- --coverage
```

### Test Structure

```typescript
// __tests__/actions/todos.test.ts
import { addTodo, toggleTodo } from '@/app/actions/todos';

describe('addTodo', () => {
  it('creates todo with valid title', async () => {
    const formData = new FormData();
    formData.set('title', 'Test task');

    const result = await addTodo(formData);

    expect(result.success).toBe(true);
    expect(result.data.title).toBe('Test task');
  });

  it('rejects empty title', async () => {
    const formData = new FormData();
    formData.set('title', '   ');

    const result = await addTodo(formData);

    expect(result.success).toBe(false);
    expect(result.error.type).toBe('ValidationError');
  });
});
```

### Accessibility Testing

```bash
# Install accessibility testing tools
npm install --save-dev @axe-core/react

# Manual testing checklist:
# 1. Keyboard navigation (Tab, Enter, Space)
# 2. Screen reader (NVDA, VoiceOver)
# 3. Focus indicators visible
# 4. ARIA labels present
```

## Styling Guide

### Tailwind CSS Patterns

```tsx
// Mobile-first responsive design
<div className="
  w-full           /* Mobile: full width */
  sm:w-96          /* Small screens: 24rem */
  md:w-[600px]     /* Medium: 600px */
  lg:w-[800px]     /* Large: 800px */
">
  {/* Content */}
</div>

// Glassmorphism theme
<div className="
  bg-white/80              /* Semi-transparent white */
  dark:bg-gray-800/80      /* Dark mode */
  backdrop-blur-lg         /* Blur background */
  rounded-xl               /* Rounded corners */
  shadow-xl                /* Drop shadow */
  p-6                      /* Padding */
">
  {/* Content */}
</div>

// Focus indicators for accessibility
<button className="
  focus-visible:outline-none
  focus-visible:ring-2
  focus-visible:ring-blue-500
  focus-visible:ring-offset-2
">
  Click me
</button>
```

### Dark Mode Support

```tsx
// tailwind.config.ts
module.exports = {
  darkMode: 'class', // or 'media'
  // ...
}

// Component usage
<div className="bg-white dark:bg-gray-900 text-black dark:text-white">
  {/* Automatically switches based on system preference or class */}
</div>
```

## Performance Optimization

### Bundle Analysis

```bash
# Install bundle analyzer
npm install --save-dev @next/bundle-analyzer

# Add to next.config.js
const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
});

module.exports = withBundleAnalyzer({
  // Next.js config
});

# Run analysis
ANALYZE=true npm run build
```

### Performance Targets (from Success Criteria)

- Initial page load: <2 seconds (SC-001)
- Toggle feedback: <100ms (SC-003)
- Form validation: <200ms (SC-008)
- Smooth scrolling with 1000+ tasks (SC-007)

## Debugging

### Common Issues

**Issue**: "Module not found: Can't resolve '@/...'"
**Solution**: Check `tsconfig.json` has correct path aliases:
```json
{
  "compilerOptions": {
    "paths": {
      "@/*": ["./*"]
    }
  }
}
```

**Issue**: "TypeError: Cannot read property 'map' of undefined"
**Solution**: Add null checks and loading states:
```tsx
if (!result.success) return <div>Error</div>;
if (result.data.length === 0) return <div>No tasks</div>;
```

**Issue**: "Error: Cannot access file system in Client Component"
**Solution**: Move file I/O to Server Actions (marked with 'use server')

### Logging

```typescript
// Development logs (stripped in production)
if (process.env.NODE_ENV === 'development') {
  console.log('Debug info:', data);
}

// Error logs (always included)
console.error('Operation failed:', error);
```

## Deployment

### Production Build

```bash
# Build for production
npm run build

# Test production build locally
npm run start

# Check for TypeScript errors
npm run type-check

# Check for linting errors
npm run lint
```

### Vercel Deployment (Recommended)

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel
```

### Environment Variables

```env
# .env.local (not committed to git)
TODO_STORAGE_PATH=/custom/path/tasks.json  # Optional: override storage path
```

## Data Compatibility with Phase 1 CLI

### Verification Steps

1. **Create task in Phase 1 CLI**:
   ```bash
   cd phase-1
   uv run python -m src.main
   # Add a task
   ```

2. **Verify in Phase 2 Web UI**:
   ```bash
   cd phase-2
   npm run dev
   # Open http://localhost:3000
   # Task should appear in web UI
   ```

3. **Create task in Web UI, verify in CLI**:
   - Add task in web browser
   - Check in CLI with `list` command
   - Should show the same task

### Storage Location

Both Phase 1 and Phase 2 use: `~/.todo-cli/tasks.json`

- Linux/Mac: `/home/username/.todo-cli/tasks.json`
- Windows: `C:\Users\username\.todo-cli\tasks.json`

## Resources

- [Next.js 14 Documentation](https://nextjs.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Zod Documentation](https://zod.dev/)
- [lucide-react Icons](https://lucide.dev/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)

## Support

For issues or questions:
1. Check specs/003-nextjs-todo-ui/spec.md for requirements
2. Review specs/003-nextjs-todo-ui/plan.md for design decisions
3. Consult specs/003-nextjs-todo-ui/contracts/server-actions.md for API details
