// T026, T028-T030, T050-T056, T062-T068, T075-T085: TodoItem Client Component
'use client';

import { useState, useOptimistic } from 'react';
import { Check, Circle, Trash2, Edit3, X } from 'lucide-react';
import { toggleTodo, deleteTodo, updateTodo } from '@/app/actions/todos';
import { formatDate } from '@/lib/utils';
import type { Todo } from '@/lib/types';
import { Button } from './ui/Button';
import { Input } from './ui/Input';

export function TodoItem({ todo }: { todo: Todo }) {
  const [optimisticTodo, setOptimisticTodo] = useOptimistic(todo);
  const [isEditing, setIsEditing] = useState(false);
  const [editTitle, setEditTitle] = useState(todo.title);
  const [editDescription, setEditDescription] = useState(todo.description);
  const [error, setError] = useState('');

  async function handleToggle() {
    const newStatus = optimisticTodo.status === 'completed' ? 'pending' : 'completed';
    setOptimisticTodo({ ...todo, status: newStatus });
    const result = await toggleTodo(todo.id);
    if (!result.success) {
      alert(result.error.message);
    }
  }

  async function handleDelete() {
    if (!confirm(`Delete task: ${todo.title}?`)) return;
    const result = await deleteTodo(todo.id);
    if (!result.success) {
      alert(result.error.message);
    }
  }

  async function handleUpdate(e: React.FormEvent) {
    e.preventDefault();
    const formData = new FormData();
    formData.set('title', editTitle);
    formData.set('description', editDescription);

    const result = await updateTodo(todo.id, formData);
    if (result.success) {
      setIsEditing(false);
      setError('');
    } else {
      setError(result.error.message);
    }
  }

  if (isEditing) {
    return (
      <div className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-lg rounded-xl p-4 shadow-lg">
        <form onSubmit={handleUpdate} className="space-y-3">
          <Input
            value={editTitle}
            onChange={(e) => setEditTitle(e.target.value)}
            placeholder="Title"
            error={error}
          />
          <Input
            value={editDescription}
            onChange={(e) => setEditDescription(e.target.value)}
            placeholder="Description (optional)"
          />
          <div className="flex gap-2">
            <Button type="submit" variant="primary">Save</Button>
            <Button type="button" variant="secondary" onClick={() => setIsEditing(false)}>
              Cancel
            </Button>
          </div>
        </form>
      </div>
    );
  }

  return (
    <div className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-lg rounded-xl p-4 shadow-lg hover:shadow-xl transition-shadow">
      <div className="flex items-start gap-3">
        <button
          onClick={handleToggle}
          className="mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 rounded"
          aria-label={optimisticTodo.status === 'completed' ? "Mark as incomplete" : "Mark as complete"}
        >
          {optimisticTodo.status === 'completed' ? (
            <Check className="w-6 h-6 text-green-600" />
          ) : (
            <Circle className="w-6 h-6 text-gray-400" />
          )}
        </button>

        <div className="flex-1">
          <h3 className={`font-semibold text-lg ${optimisticTodo.status === 'completed' ? 'line-through text-gray-500' : 'text-gray-900 dark:text-gray-100'}`}>
            {optimisticTodo.title}
          </h3>
          {optimisticTodo.description && (
            <p className="text-gray-600 dark:text-gray-400 mt-1">{optimisticTodo.description}</p>
          )}
          <p className="text-sm text-gray-500 dark:text-gray-500 mt-2">
            {formatDate(optimisticTodo.createdAt)}
          </p>
        </div>

        <div className="flex gap-2">
          <button
            onClick={() => setIsEditing(true)}
            className="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            aria-label={`Edit task ${todo.id}`}
          >
            <Edit3 className="w-5 h-5 text-gray-600 dark:text-gray-400" />
          </button>
          <button
            onClick={handleDelete}
            className="p-2 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg focus:outline-none focus:ring-2 focus:ring-red-500"
            aria-label={`Delete task ${todo.id}`}
          >
            <Trash2 className="w-5 h-5 text-red-600" />
          </button>
        </div>
      </div>
    </div>
  );
}
