"""Task Manager service for Todo Console App."""

from models.task import Task


class TaskManager:
    """Manages tasks with CRUD operations and undo support."""

    def __init__(self):
        """Initialize TaskManager with empty task list and undo history."""
        self._tasks: list[Task] = []
        self._next_id: int = 1
        self._history: list[dict] = []
        self._id_index: dict[int, int] = {}

    def add_task(self, title: str, description: str = "") -> dict:
        """Add a new task to the task list.

        Args:
            title: Brief description of task. Must be non-empty.
            description: Detailed information about task. Defaults to empty string.

        Returns:
            Response dict with status and task data

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            task_id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )

        self._tasks.append(task)
        self._id_index[task.id] = len(self._tasks) - 1
        self._next_id += 1

        self._history.append({
            "action": "add_task",
            "task_id": task.id
        })

        return {
            "status": "success",
            "task": task.to_dict()
        }

    def get_all_tasks(self) -> dict:
        """Retrieve all tasks in creation order.

        Returns:
            Response dict with status and list of tasks
        """
        return {
            "status": "success",
            "tasks": [task.to_dict() for task in self._tasks]
        }

    def _find_task_index(self, task_id: int) -> int:
        """Find task index by ID.

        Args:
            task_id: Task ID to find

        Returns:
            Index of task in tasks list

        Raises:
            ValueError: If task_id is not positive
            KeyError: If task_id does not exist
        """
        if task_id <= 0:
            raise ValueError("Task ID must be positive")

        if task_id not in self._id_index:
            raise KeyError(f"Task {task_id} not found")

        return self._id_index[task_id]

    def update_task(self, task_id: int, title: str = None,
                  description: str = None) -> dict:
        """Update an existing task's title and/or description.

        Args:
            task_id: ID of task to update. Must be positive integer.
            title: New title for task. If None, title unchanged.
            description: New description for task. If None, description unchanged.

        Returns:
            Response dict with status and updated task data

        Raises:
            ValueError: If task_id is not positive integer
            ValueError: If title is not empty string but contains only whitespace
            KeyError: If task_id does not exist
        """
        if task_id <= 0:
            raise ValueError("Task ID must be positive")

        if title is not None and not title.strip():
            raise ValueError("Task title cannot be empty")

        index = self._find_task_index(task_id)
        task = self._tasks[index]

        previous_state = task.to_dict()

        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()

        self._history.append({
            "action": "update_task",
            "task_id": task_id,
            "previous_state": previous_state
        })

        return {
            "status": "success",
            "task": task.to_dict()
        }

    def delete_task(self, task_id: int) -> dict:
        """Delete a task from the task list.

        Args:
            task_id: ID of task to delete. Must be positive integer.

        Returns:
            Response dict with status and message

        Raises:
            ValueError: If task_id is not positive integer
            KeyError: If task_id does not exist
        """
        index = self._find_task_index(task_id)
        deleted_task = self._tasks.pop(index)

        self._id_index = {
            t.id: i for i, t in enumerate(self._tasks)
        }

        self._history.append({
            "action": "delete_task",
            "task_id": task_id,
            "deleted_task": deleted_task.to_dict()
        })

        return {
            "status": "success",
            "message": f"Task {task_id} deleted"
        }

    def mark_complete(self, task_id: int) -> dict:
        """Mark a task as completed.

        Args:
            task_id: ID of task to mark complete. Must be positive integer.

        Returns:
            Response dict with status and updated task data

        Raises:
            ValueError: If task_id is not positive integer
            KeyError: If task_id does not exist
        """
        index = self._find_task_index(task_id)
        task = self._tasks[index]

        previous_state = task.to_dict()
        task.completed = True

        self._history.append({
            "action": "mark_complete",
            "task_id": task_id,
            "previous_state": previous_state
        })

        return {
            "status": "success",
            "task": task.to_dict()
        }

    def undo(self) -> dict:
        """Undo the most recent operation.

        Returns:
            Response dict with status and message

        Raises:
            IndexError: If no operations to undo (history empty)
        """
        if not self._history:
            raise IndexError("No operations to undo")

        record = self._history.pop()
        action = record["action"]
        task_id = record["task_id"]

        if action == "add_task":
            task_index = self._id_index[task_id]
            self._tasks.pop(task_index)
            self._id_index = {
                t.id: i for i, t in enumerate(self._tasks)
            }

            return {
                "status": "success",
                "message": f"Undid: add_task (Task {task_id})"
            }

        elif action == "update_task":
            index = self._id_index[task_id]
            task = self._tasks[index]
            previous = record["previous_state"]
            task.title = previous["title"]
            task.description = previous["description"]

            return {
                "status": "success",
                "message": f"Undid: update_task (Task {task_id})"
            }

        elif action == "delete_task":
            deleted = record["deleted_task"]
            task = Task(
                task_id=deleted["id"],
                title=deleted["title"],
                description=deleted["description"],
                completed=deleted["completed"]
            )
            self._tasks.append(task)
            self._id_index[task.id] = len(self._tasks) - 1

            return {
                "status": "success",
                "message": f"Undid: delete_task (Task {task_id})"
            }

        elif action == "mark_complete":
            index = self._id_index[task_id]
            task = self._tasks[index]
            previous = record["previous_state"]
            task.completed = previous["completed"]

            return {
                "status": "success",
                "message": f"Undid: mark_complete (Task {task_id})"
            }
