"""Task model for the Todo CLI application."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique numeric identifier (auto-assigned by repository)
        title: Short description of the task (required, non-empty)
        description: Detailed information about the task (optional)
        is_completed: Completion status (True = completed, False = incomplete)
        created_at: Timestamp when task was created (auto-assigned)
    """

    id: int
    title: str
    description: str = ""
    is_completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    @property
    def status_indicator(self) -> str:
        """Return visual status indicator for CLI display."""
        return "[X]" if self.is_completed else "[ ]"

    @property
    def status_color(self) -> str:
        """Return Rich color code for status display."""
        return "green" if self.is_completed else "default"
