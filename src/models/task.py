"""Task data model for Todo Console App."""


class Task:
    """Represents a single todo item."""

    def __init__(self, task_id: int, title: str, description: str, completed: bool = False):
        """Initialize a new Task.

        Args:
            task_id: Unique identifier for the task
            title: Brief description of the task (required)
            description: Detailed information about the task (optional)
            completed: Whether the task is completed (defaults to False)
        """
        self.id = task_id
        self.title = title.strip() if title else ""
        self.description = description.strip() if description else ""
        self.completed = completed

    def to_dict(self) -> dict:
        """Convert task to dictionary for display/serialization.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def __repr__(self) -> str:
        """String representation of Task for debugging."""
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"
