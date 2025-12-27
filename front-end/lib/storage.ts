// T014, T015, T016: Storage helper functions
import fs from 'fs';
import path from 'path';
import os from 'os';
import type { Todo, TodoStorage } from './types';

export function getStoragePath(): string {
  const homeDir = os.homedir();
  const storageDir = path.join(homeDir, '.todo-cli');

  if (!fs.existsSync(storageDir)) {
    fs.mkdirSync(storageDir, { recursive: true });
  }

  return path.join(storageDir, 'tasks.json');
}

// T004: Handle tri-state status with backward compatibility
function deserializeTodo(json: TodoStorage['tasks'][0]): Todo {
  return {
    id: json.id,
    title: json.title,
    description: json.description,
    // Priority: status field > is_completed fallback > default pending
    status: json.status ?? (json.is_completed ? 'completed' : 'pending'),
    createdAt: json.created_at,
    lastModified: json.last_modified
  };
}

// T004: Write both status and is_completed for CLI compatibility
function serializeTodo(todo: Todo): TodoStorage['tasks'][0] {
  return {
    id: todo.id,
    title: todo.title,
    description: todo.description,
    is_completed: todo.status === 'completed',  // Phase 1 CLI compatibility
    created_at: todo.createdAt,
    status: todo.status,  // Phase 2 field
    last_modified: todo.lastModified  // Phase 2 field
  };
}

export function readStorage(): TodoStorage {
  const filePath = getStoragePath();

  try {
    if (!fs.existsSync(filePath)) {
      return { next_id: 1, tasks: [] };
    }

    const content = fs.readFileSync(filePath, 'utf-8');
    const data = JSON.parse(content) as TodoStorage;
    return data;
  } catch (error) {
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

  try {
    fs.writeFileSync(tempPath, JSON.stringify(storage, null, 2), 'utf-8');
    fs.renameSync(tempPath, filePath);
  } catch (error) {
    throw new Error(`Could not save to file: ${error}`);
  }
}

export function getTodos(): Todo[] {
  const storage = readStorage();
  return storage.tasks.map(deserializeTodo).sort((a, b) => a.id - b.id);
}
