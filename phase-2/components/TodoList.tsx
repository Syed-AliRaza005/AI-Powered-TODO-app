// T024, T027: TodoList Server Component
import { TodoItem } from './TodoItem';
import { EmptyState } from './EmptyState';
import type { Todo } from '@/lib/types';

export function TodoList({ todos }: { todos: Todo[] }) {
  if (todos.length === 0) {
    return <EmptyState />;
  }

  return (
    <div className="space-y-3">
      {todos.map((todo) => (
        <TodoItem key={todo.id} todo={todo} />
      ))}
    </div>
  );
}
