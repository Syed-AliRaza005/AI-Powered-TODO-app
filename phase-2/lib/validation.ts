// Zod validation schemas
import { z } from 'zod';

// T003: Status field validation
export const taskStatusSchema = z.enum(['pending', 'completed', 'cancelled']);

export const todoSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(
      val => val.length > 0,
      { message: "Task title cannot be empty or whitespace-only" }
    ),
  description: z.string()
    .optional()
    .default("")
    .transform(val => val || "")
});

export const todoUpdateSchema = z.object({
  title: z.string()
    .min(1, "Title cannot be empty")
    .transform(val => val.trim())
    .refine(
      val => val.length > 0,
      { message: "Task title cannot be empty or whitespace-only" }
    )
    .optional(),
  description: z.string()
    .optional()
    .transform(val => val ?? "")
});

export type TodoInput = z.infer<typeof todoSchema>;
export type TodoUpdateInput = z.infer<typeof todoUpdateSchema>;
