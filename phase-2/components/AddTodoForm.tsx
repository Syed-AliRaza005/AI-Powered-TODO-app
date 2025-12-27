// T039-T045: AddTodoForm Client Component
'use client';

import { useFormStatus } from 'react-dom';
import { useState } from 'react';
import { Plus } from 'lucide-react';
import { addTodo } from '@/app/actions/todos';
import { Button } from './ui/Button';
import { Input } from './ui/Input';

function SubmitButton() {
  const { pending } = useFormStatus();
  return (
    <Button type="submit" disabled={pending} className="w-full sm:w-auto">
      {pending ? (
        'Adding...'
      ) : (
        <>
          <Plus className="w-5 h-5 mr-2" />
          Add Task
        </>
      )}
    </Button>
  );
}

export function AddTodoForm() {
  const [error, setError] = useState('');

  async function handleSubmit(formData: FormData) {
    const result = await addTodo(formData);
    if (result.success) {
      setError('');
      // Clear form
      const form = document.getElementById('add-todo-form') as HTMLFormElement;
      form?.reset();
    } else {
      setError(result.error.message);
    }
  }

  return (
    <form
      id="add-todo-form"
      action={handleSubmit}
      className="bg-white/90 dark:bg-gray-800/90 backdrop-blur-lg rounded-xl p-6 shadow-xl mb-6"
    >
      <h2 className="text-2xl font-bold text-gray-900 dark:text-gray-100 mb-4">
        Add New Task
      </h2>
      <div className="space-y-4">
        <Input
          name="title"
          placeholder="Task title"
          required
          error={error}
        />
        <Input
          name="description"
          placeholder="Description (optional)"
        />
        <SubmitButton />
      </div>
    </form>
  );
}
