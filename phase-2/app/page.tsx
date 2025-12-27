// T023, T044: Main page Server Component
import { getTodos } from './actions/todos';
import { TodoList } from '@/components/TodoList';
import { AddTodoForm } from '@/components/AddTodoForm';

export default async function Home() {
  const result = await getTodos();

  if (!result.success) {
    return (
      <main className="min-h-screen p-4 sm:p-8">
        <div className="max-w-3xl mx-auto">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-gray-100 mb-8 text-center">
            Todo App
          </h1>
          <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-xl p-6">
            <p className="text-red-800 dark:text-red-200">
              Error loading todos: {result.error.message}
            </p>
          </div>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen p-4 sm:p-8">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-900 dark:text-gray-100 mb-8 text-center">
          My Todos
        </h1>

        <AddTodoForm />

        <div className="mt-6">
          <TodoList todos={result.data} />
        </div>
      </div>
    </main>
  );
}
