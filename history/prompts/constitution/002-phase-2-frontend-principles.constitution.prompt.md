---
id: 002
title: Update Constitution Phase 2 Frontend
stage: constitution
date: 2025-12-25
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 002-file-storage
user: ali_raza
command: /sp.constitution
labels: ["frontend", "nextjs", "typescript", "constitution"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

/constitution:
1. "Legacy Migration": Always analyze the provided Console App logic first. Extract the core functions (add, delete, update, search) and map them to Next.js Server Actions.
2. "App Router Architecture": Use Next.js 14 App Router. Place page layouts in /app, reusable UI in /components/ui, and business logic in /lib.
3. "Strict Type Safety": Convert all console data structures into TypeScript Interfaces. Use Zod for any form/input validation.
4. "UI Execution": Use Tailwind CSS for styling. Implement a "Glassmorphism" or "Clean Minimalist" theme by default. Use 'lucide-react' for icons.
5. "State Management": Use React 'useOptimistic' for todo toggling and 'useFormStatus' for loading states to ensure the UI feels instant.
6. "Component Pattern": Split the UI into:
   - TodoList (Server Component)
   - TodoItem (Client Component for interactivity)
   - AddTodoForm (Client Component with Server Action)
7. "Code Style": Write self-documenting code. Avoid large files; if a component is >80 lines, break it into smaller sub-components.

/sp: "Expert Next.js Architect mode activated. I will now transform your Console App logic into a high-end Full-Stack Todo UI. Send me the console code, and I will generate the directory structure and component code following the constitution."

for more detail for just front-end you also read hackathon.md file section phase2 where all thing are provided but i want just front-end not all thing

## Response snapshot

Constitution updated from version 1.0.0 to 2.0.0 with comprehensive Phase 2 Frontend Architecture principles.

**Major Changes:**
- Added 7 new NON-NEGOTIABLE principles (IX-XV) for Next.js 14 frontend development
- Principle IX: Legacy Migration Pattern - systematic mapping from Python CLI to Next.js
- Principle X: App Router Architecture - clear directory structure for phase-2/
- Principle XI: Strict Type Safety - TypeScript + Zod validation
- Principle XII: UI Execution Standards - Tailwind + lucide-react + accessibility
- Principle XIII: State Management & Performance - useOptimistic + useFormStatus
- Principle XIV: Component Pattern - TodoList (Server) + TodoItem/AddTodoForm (Client)
- Principle XV: Code Style & Self-Documentation - components under 80 lines

**Preserved:**
- All Phase 1 Backend/CLI principles (I-VIII) remain unchanged
- Modular architecture, type safety, TDD, validation patterns maintained

**New Quality Gates:**
- TypeScript compilation must pass (tsc --noEmit)
- ESLint zero warnings
- Component size enforcement (<80 lines)
- Accessibility checks (axe-core)
- Server Components as default

**Cross-Phase Consistency Rules:**
- Data models must match between Python (phase-1) and TypeScript (phase-2)
- Business logic semantics preserved during migration
- Validation rules consistent across CLI and Web UI

## Outcome

- ✅ Impact: Constitution version 2.0.0 ratified with comprehensive Next.js frontend principles
- 🧪 Tests: none (constitution document)
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Read phase-1 console code to begin frontend implementation following new principles
- 🧠 Reflection: Major version bump justified by adding entire Phase 2 architecture layer while preserving Phase 1 backend principles. Constitution now provides clear guidance for full-stack todo application development with explicit migration patterns from CLI to web UI.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): Manual validation - PASS (all placeholders filled, principles well-structured, NON-NEGOTIABLE markers appropriate)
- Prompt variant (if applicable): direct-principle-injection-v1
- Next experiment (smallest change to try): Consider splitting frontend principles into separate constitution file if phase-2 becomes independent project
