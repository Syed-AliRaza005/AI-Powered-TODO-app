# Next.js Todo Web UI

A modern, responsive todo application built with Next.js 14, TypeScript, and Tailwind CSS.

## Features

- ✅ View all todos with clean, organized interface
- ➕ Create new todos with instant feedback
- ✓ Toggle completion status with optimistic updates
- ✏️ Edit existing todos inline
- 🗑️ Delete todos with confirmation
- 📱 Fully responsive (mobile, tablet, desktop)
- ⌨️ Keyboard accessible (WCAG 2.1 AA compliant)
- 🎨 Glassmorphism design with dark mode support
- 💾 100% data compatible with Phase 1 CLI app

## Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript 5.x (strict mode)
- **Styling**: Tailwind CSS 3.x
- **Validation**: Zod 3.x
- **Icons**: Lucide React
- **Storage**: Shared JSON file with Phase 1 CLI (`~/.todo-cli/tasks.json`)

## Getting Started

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Run development server**:
   ```bash
   npm run dev
   ```

3. **Open browser**:
   Navigate to [http://localhost:3000](http://localhost:3000)

## Project Structure

```
phase-2/
├── app/
│   ├── actions/
│   │   └── todos.ts          # Server Actions (CRUD operations)
│   ├── layout.tsx             # Root layout
│   ├── page.tsx               # Main page (Server Component)
│   └── globals.css            # Tailwind styles
├── components/
│   ├── ui/
│   │   ├── Button.tsx         # Reusable button component
│   │   └── Input.tsx          # Reusable input component
│   ├── TodoList.tsx           # Server Component - renders todo list
│   ├── TodoItem.tsx           # Client Component - interactive todo
│   ├── AddTodoForm.tsx        # Client Component - create form
│   └── EmptyState.tsx         # Empty state display
├── lib/
│   ├── types.ts               # TypeScript interfaces
│   ├── validation.ts          # Zod schemas
│   ├── storage.ts             # File I/O helpers
│   └── utils.ts               # Utility functions
└── public/                    # Static assets

## Key Features

### Server Components

- Main page and TodoList are Server Components for optimal performance
- Reduces JavaScript bundle size
- Faster initial page load

### Optimistic Updates

- TodoItem uses React's `useOptimistic` hook
- Instant UI feedback (<100ms)
- Automatic revert on errors

### Type Safety

- TypeScript strict mode enabled
- Zod runtime validation
- No `any` types

### Accessibility

- Semantic HTML elements
- ARIA labels on all interactive elements
- Keyboard navigation (Tab, Enter, Space)
- Focus indicators visible
- Screen reader compatible

### Phase 1 CLI Compatibility

The web UI shares the same data storage with the Phase 1 CLI application:
- Both read/write `~/.todo-cli/tasks.json`
- Tasks created in CLI appear in web UI
- Tasks created in web UI appear in CLI
- Same validation rules and data structure

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - TypeScript type checking

## Constitution Compliance

This implementation follows Constitution v2.0.0 Phase 2 Frontend Architecture:

- ✅ **Principle IX**: Legacy Migration Pattern (maps Phase 1 CLI methods to Server Actions)
- ✅ **Principle X**: App Router Architecture (proper directory structure)
- ✅ **Principle XI**: Strict Type Safety (TypeScript + Zod)
- ✅ **Principle XII**: UI Execution Standards (Tailwind + lucide-react + WCAG 2.1 AA)
- ✅ **Principle XIII**: State Management (useOptimistic + useFormStatus)
- ✅ **Principle XIV**: Component Pattern (Server/Client split)
- ✅ **Principle XV**: Code Style (components <80 lines, self-documenting)

## Performance

- Initial page load: <2 seconds
- Toggle feedback: <100ms (optimistic updates)
- Form validation: <200ms
- Handles 1000+ tasks smoothly

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

Mobile responsive down to 320px width.

## License

MIT
