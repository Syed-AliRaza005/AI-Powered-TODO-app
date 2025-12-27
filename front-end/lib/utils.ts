// Utility functions (simplified without external dependencies)
import React from 'react';
import type { Todo, GroupedTodos } from './types';

export function cn(...inputs: (string | undefined | null | false)[]) {
  return inputs.filter(Boolean).join(' ');
}

export function formatDate(dateString: string): string {
  try {
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    }).format(date);
  } catch {
    return dateString;
  }
}

// T005: Filter tasks by search query
export function filterTasksBySearch(tasks: Todo[], query: string): Todo[] {
  const lowerQuery = query.toLowerCase().trim();

  if (!lowerQuery) return tasks;

  return tasks.filter(task =>
    task.title.toLowerCase().includes(lowerQuery) ||
    task.description.toLowerCase().includes(lowerQuery)
  );
}

// T005: Highlight matched text with <mark> tags
export function highlightText(text: string, query: string): React.ReactNode {
  if (!query.trim()) return text;

  const lowerText = text.toLowerCase();
  const lowerQuery = query.toLowerCase().trim();
  const parts: React.ReactNode[] = [];
  let lastIndex = 0;

  let index = lowerText.indexOf(lowerQuery);
  while (index !== -1) {
    // Text before match
    if (index > lastIndex) {
      parts.push(text.substring(lastIndex, index));
    }

    // Matched text (highlighted)
    parts.push(
      React.createElement(
        'mark',
        { key: index, className: 'bg-yellow-200 dark:bg-yellow-900' },
        text.substring(index, index + query.length)
      )
    );

    lastIndex = index + query.length;
    index = lowerText.indexOf(lowerQuery, lastIndex);
  }

  // Remaining text
  if (lastIndex < text.length) {
    parts.push(text.substring(lastIndex));
  }

  return parts;
}

// T005: Group todos by status
export function groupTodosByStatus(todos: Todo[]): GroupedTodos {
  return {
    pending: todos.filter(t => t.status === 'pending'),
    completed: todos.filter(t => t.status === 'completed'),
    cancelled: todos.filter(t => t.status === 'cancelled')
  };
}
