"""Task repository for managing in-memory task storage."""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
from .models import Task


class TodoError(Exception):
    """Base exception for todo application errors."""

    pass


class ValidationError(TodoError):
    """Raised when input validation fails."""

    pass


class TaskNotFoundError(TodoError):
    """Raised when a task ID doesn't exist."""

    def __init__(self, task_id: int):
        self.task_id = task_id
        self.message = f"Task with ID {task_id} not found"
        super().__init__(self.message)


class InvalidInputError(TodoError):
    """Raised when input format is invalid (e.g., non-numeric ID)."""

    pass


class TaskRepository:
    """Manages in-memory task storage and operations."""

    def __init__(self) -> None:
        """Initialize the repository with empty storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
        self._storage_path = self._get_storage_path()
        self._load_from_file()

    def add(self, title: str, description: str = "") -> Task:
        """
        Create a new task with validation.

        Args:
            title: Task title (required, non-empty)
            description: Task description (optional, defaults to empty string)

        Returns:
            Task: The newly created task with assigned ID

        Raises:
            ValidationError: If title is empty or whitespace-only
        """
        # Validate title
        cleaned_title = self._validate_title(title)

        # Create task with auto-incremented ID
        task_id = self._next_id
        task = Task(
            id=task_id, title=cleaned_title, description=description, is_completed=False
        )

        # Store task and increment counter
        self._tasks[task_id] = task
        self._next_id += 1
        self._save_to_file()

        return task

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns:
            List[Task]: All tasks in ID order (empty list if no tasks)
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def get_by_id(self, task_id: int) -> Task:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            Task: The task with the given ID

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        return self._tasks[task_id]

    def update(
        self, task_id: int, title: Optional[str] = None, description: Optional[str] = None
    ) -> Task:
        """
        Update a task's title and/or description.

        Args:
            task_id: The unique identifier of the task to update
            title: New title (None = keep current value)
            description: New description (None = keep current value)

        Returns:
            Task: The updated task

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            ValidationError: If new title is empty or whitespace-only
        """
        # Get existing task
        task = self.get_by_id(task_id)

        # Update title if provided
        if title is not None:
            task.title = self._validate_title(title)

        # Update description if provided
        if description is not None:
            task.description = description

        self._save_to_file()
        return task

    def delete(self, task_id: int) -> None:
        """
        Permanently remove a task from the repository.

        Args:
            task_id: The unique identifier of the task to delete

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        del self._tasks[task_id]
        self._save_to_file()

    def toggle_completion(self, task_id: int) -> Task:
        """
        Toggle a task's completion status (True ↔ False).

        Args:
            task_id: The unique identifier of the task

        Returns:
            Task: The task with updated completion status

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        task = self.get_by_id(task_id)
        task.is_completed = not task.is_completed
        self._save_to_file()
        return task

    def clear_all(self) -> None:
        """
        Delete all tasks permanently and reset ID counter.

        This operation clears all tasks AND resets the next_id to 1.
        New tasks after clear will start from ID 1 again.
        """
        self._tasks.clear()
        self._next_id = 1  # Reset ID counter when clearing all
        self._save_to_file()

    def _validate_title(self, title: str) -> str:
        """
        Validate task title according to business rules.

        Args:
            title: The title to validate

        Returns:
            str: Stripped/cleaned title

        Raises:
            ValidationError: If title is invalid
        """
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty or whitespace-only")
        return title.strip()

    def _get_storage_path(self) -> Path:
        """Get the path to the storage file."""
        home = Path.home()
        storage_dir = home / ".todo-cli"
        storage_dir.mkdir(exist_ok=True)
        return storage_dir / "tasks.json"

    def _load_from_file(self) -> None:
        """Load tasks from JSON file."""
        try:
            if not self._storage_path.exists():
                return  # No file yet, start empty

            with open(self._storage_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Restore next_id
            self._next_id = data.get('next_id', 1)

            # Restore tasks
            for task_data in data.get('tasks', []):
                task = Task(
                    id=task_data['id'],
                    title=task_data['title'],
                    description=task_data.get('description', ''),
                    is_completed=task_data.get('is_completed', False),
                    created_at=datetime.fromisoformat(task_data['created_at'])
                )
                self._tasks[task.id] = task

        except json.JSONDecodeError:
            # Corrupted file - backup and start fresh
            if self._storage_path.exists():
                backup_path = self._storage_path.with_suffix('.backup')
                self._storage_path.rename(backup_path)
                print(f"Warning: Corrupted storage backed up to {backup_path}")
        except Exception as e:
            # Other errors - warn but continue
            print(f"Warning: Could not load storage file: {e}")
            print("Running in memory-only mode.")

    def _save_to_file(self) -> None:
        """Save all tasks to JSON file."""
        try:
            # Prepare data
            data = {
                'next_id': self._next_id,
                'tasks': [
                    {
                        'id': task.id,
                        'title': task.title,
                        'description': task.description,
                        'is_completed': task.is_completed,
                        'created_at': task.created_at.isoformat()
                    }
                    for task in self._tasks.values()
                ]
            }

            # Atomic write: write to temp file then rename
            temp_path = self._storage_path.with_suffix('.tmp')
            with open(temp_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)

            # Atomic rename
            temp_path.replace(self._storage_path)

        except (OSError, IOError) as e:
            # Permission or disk errors - warn but continue
            print(f"Warning: Could not save to file: {e}")
            print("Running in memory-only mode.")
