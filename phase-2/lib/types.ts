// TypeScript interfaces for the application

// T002: Task status enum (tri-state)
export type TaskStatus = 'pending' | 'completed' | 'cancelled';

// T002: Theme mode type
export type ThemeMode = 'light' | 'dark' | 'system';

export interface Todo {
  id: number;
  title: string;
  description: string;
  status: TaskStatus;  // Changed from isCompleted boolean
  createdAt: string;
  lastModified?: string;  // New field for audit trail
}

export type ActionSuccess<T> = {
  success: true;
  data: T;
};

export type ActionError = {
  success: false;
  error: {
    type: 'TaskNotFoundError' | 'ValidationError' | 'StorageError' | 'UnknownError';
    message: string;
    field?: string;
    taskId?: number;
  };
};

export type ActionResult<T> = ActionSuccess<T> | ActionError;

export interface TodoFormData {
  title: string;
  description?: string;
}

export interface TodoUpdateData {
  title?: string;
  description?: string;
}

export interface TodoStorage {
  next_id: number;
  tasks: Array<{
    id: number;
    title: string;
    description: string;
    is_completed: boolean;  // Phase 1 CLI compatibility
    created_at: string;
    status?: TaskStatus;  // Phase 2 field
    last_modified?: string;  // Phase 2 field
  }>;
}

// T002: Theme preference interface
export interface ThemePreference {
  mode: ThemeMode;
}

// T002: Sidebar state interface
export interface SidebarState {
  isOpen: boolean;
}

// T002: Search state interface
export interface SearchState {
  query: string;
  debouncedQuery: string;
}

// T002: Grouped todos by status
export interface GroupedTodos {
  pending: Todo[];
  completed: Todo[];
  cancelled: Todo[];
}
