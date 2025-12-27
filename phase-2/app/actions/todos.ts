// Server Actions for Todo CRUD operations
'use server';

import { revalidatePath } from 'next/cache';
import { readStorage, writeStorage, getTodos as getStorageTodos } from '@/lib/storage';
import { todoSchema, todoUpdateSchema } from '@/lib/validation';
import type { ActionResult, Todo } from '@/lib/types';
import { ZodError } from 'zod';

// T015: Updated to use storage helper that handles deserialization
export async function getTodos(): Promise<ActionResult<Todo[]>> {
  try {
    const todos = getStorageTodos();
    return { success: true, data: todos };
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not read tasks: ${error}`
      }
    };
  }
}

// T013: Updated to set status='pending' and lastModified timestamp
export async function addTodo(formData: FormData): Promise<ActionResult<Todo>> {
  try {
    const title = formData.get('title') as string;
    const description = formData.get('description') as string;

    const validated = todoSchema.parse({ title, description });

    const storage = readStorage();
    const now = new Date().toISOString();

    const newTodo: Todo = {
      id: storage.next_id,
      title: validated.title,
      description: validated.description,
      status: 'pending',  // T013: Explicitly set to pending
      createdAt: now,
      lastModified: now  // T013: Track modification time
    };

    // T015: Write both formats for CLI compatibility
    storage.tasks.push({
      id: newTodo.id,
      title: newTodo.title,
      description: newTodo.description,
      is_completed: false,  // CLI compatibility
      created_at: newTodo.createdAt,
      status: newTodo.status,  // Phase 2 field
      last_modified: newTodo.lastModified  // Phase 2 field
    });
    storage.next_id += 1;

    writeStorage(storage);
    revalidatePath('/');

    return { success: true, data: newTodo };
  } catch (error) {
    if (error instanceof ZodError) {
      return {
        success: false,
        error: {
          type: 'ValidationError',
          message: error.issues[0]?.message || 'Validation failed',
          field: error.issues[0]?.path[0] as string
        }
      };
    }

    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not save task: ${error}`
      }
    };
  }
}

// T014: Updated to use status field instead of isCompleted
export async function toggleTodo(id: number): Promise<ActionResult<Todo>> {
  try {
    const storage = readStorage();
    const taskIndex = storage.tasks.findIndex(t => t.id === id);

    if (taskIndex === -1) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      };
    }

    const task = storage.tasks[taskIndex]!;
    const currentStatus = task.status ?? (task.is_completed ? 'completed' : 'pending');

    // T014: Toggle between pending and completed
    const newStatus = currentStatus === 'completed' ? 'pending' : 'completed';

    // T015: Update both fields for compatibility
    task.status = newStatus;
    task.is_completed = (newStatus === 'completed');
    task.last_modified = new Date().toISOString();

    writeStorage(storage);
    revalidatePath('/');

    // Use getTodos to properly deserialize
    const todos = getStorageTodos();
    const updatedTodo = todos.find(t => t.id === id);

    if (!updatedTodo) {
      throw new Error('Task not found after update');
    }

    return { success: true, data: updatedTodo };
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not toggle task: ${error}`
      }
    };
  }
}

export async function deleteTodo(id: number): Promise<ActionResult<void>> {
  try {
    const storage = readStorage();
    const taskIndex = storage.tasks.findIndex(t => t.id === id);

    if (taskIndex === -1) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      };
    }

    storage.tasks.splice(taskIndex, 1);
    writeStorage(storage);
    revalidatePath('/');

    return { success: true, data: undefined };
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not delete task: ${error}`
      }
    };
  }
}

export async function updateTodo(id: number, formData: FormData): Promise<ActionResult<Todo>> {
  try {
    const title = formData.get('title') as string | null;
    const description = formData.get('description') as string | null;

    const validated = todoUpdateSchema.parse({
      title: title || undefined,
      description: description || undefined
    });

    const storage = readStorage();
    const taskIndex = storage.tasks.findIndex(t => t.id === id);

    if (taskIndex === -1) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      };
    }

    const task = storage.tasks[taskIndex]!;

    // Update fields
    if (validated.title !== undefined) {
      task.title = validated.title;
    }
    if (validated.description !== undefined) {
      task.description = validated.description;
    }

    // T015: Update lastModified timestamp
    task.last_modified = new Date().toISOString();

    writeStorage(storage);
    revalidatePath('/');

    // Use getTodos to properly deserialize
    const todos = getStorageTodos();
    const updatedTodo = todos.find(t => t.id === id);

    if (!updatedTodo) {
      throw new Error('Task not found after update');
    }

    return { success: true, data: updatedTodo };
  } catch (error) {
    if (error instanceof ZodError) {
      return {
        success: false,
        error: {
          type: 'ValidationError',
          message: error.issues[0]?.message || 'Validation failed',
          field: error.issues[0]?.path[0] as string
        }
      };
    }

    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not update task: ${error}`
      }
    };
  }
}

// T011: Cancel todo (mark as cancelled from any status)
export async function cancelTodo(id: number): Promise<ActionResult<Todo>> {
  try {
    const storage = readStorage();
    const taskIndex = storage.tasks.findIndex(t => t.id === id);

    if (taskIndex === -1) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      };
    }

    const task = storage.tasks[taskIndex]!;

    // T011: Set status to cancelled
    task.status = 'cancelled';
    task.is_completed = false;  // T015: CLI compatibility
    task.last_modified = new Date().toISOString();

    writeStorage(storage);
    revalidatePath('/');

    // Use getTodos to properly deserialize
    const todos = getStorageTodos();
    const updatedTodo = todos.find(t => t.id === id);

    if (!updatedTodo) {
      throw new Error('Task not found after cancel');
    }

    return { success: true, data: updatedTodo };
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not cancel task: ${error}`
      }
    };
  }
}

// T012: Restore cancelled todo back to pending
export async function restoreTodo(id: number): Promise<ActionResult<Todo>> {
  try {
    const storage = readStorage();
    const taskIndex = storage.tasks.findIndex(t => t.id === id);

    if (taskIndex === -1) {
      return {
        success: false,
        error: {
          type: 'TaskNotFoundError',
          message: `Task with ID ${id} not found`,
          taskId: id
        }
      };
    }

    const task = storage.tasks[taskIndex]!;
    const currentStatus = task.status ?? (task.is_completed ? 'completed' : 'pending');

    // T012: Validate only cancelled tasks can be restored
    if (currentStatus !== 'cancelled') {
      return {
        success: false,
        error: {
          type: 'ValidationError',
          message: 'Can only restore cancelled tasks',
          taskId: id
        }
      };
    }

    // T012: Restore to pending status
    task.status = 'pending';
    task.is_completed = false;  // T015: CLI compatibility
    task.last_modified = new Date().toISOString();

    writeStorage(storage);
    revalidatePath('/');

    // Use getTodos to properly deserialize
    const todos = getStorageTodos();
    const updatedTodo = todos.find(t => t.id === id);

    if (!updatedTodo) {
      throw new Error('Task not found after restore');
    }

    return { success: true, data: updatedTodo };
  } catch (error) {
    return {
      success: false,
      error: {
        type: 'StorageError',
        message: `Could not restore task: ${error}`
      }
    };
  }
}
