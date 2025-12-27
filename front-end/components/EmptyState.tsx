// T025: Empty state component
export function EmptyState() {
  return (
    <div className="text-center py-12">
      <p className="text-gray-600 dark:text-gray-400 text-lg">
        No todos yet. Create your first task to get started!
      </p>
    </div>
  );
}
