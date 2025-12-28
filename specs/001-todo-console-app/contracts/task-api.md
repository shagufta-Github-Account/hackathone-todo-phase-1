# Task API Contracts

**Feature**: 001-todo-console-app
**Date**: 2025-12-29
**Purpose**: Define interface contracts for task management operations

## Overview

Task Manager service provides business logic for task CRUD operations with undo support. CLI layer interacts with Task Manager through these defined contracts.

## Service Interface: TaskManager

### Methods

#### 1. add_task(title: str, description: str = "") -> Task

Adds a new task to the task list.

**Input Parameters**:
- `title` (str, required): Brief description of the task. Must be non-empty after stripping whitespace.
- `description` (str, optional): Detailed information about the task. Defaults to empty string.

**Returns**: `Task` object with generated ID and default `completed = False`

**Raises**:
- `ValueError`: If title is empty or contains only whitespace

**Success Response**:
```python
{
    "status": "success",
    "task": {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completed": false
    }
}
```

**Error Response**:
```python
{
    "status": "error",
    "message": "Task title cannot be empty"
}
```

**Side Effects**:
- Adds task to internal task list
- Increments ID counter
- Records operation in undo history

**Reversible**: Yes - `undo()` removes the task

---

#### 2. get_all_tasks() -> List[Task]

Retrieves all tasks in creation order.

**Input Parameters**: None

**Returns**: List of all `Task` objects, ordered by creation time (oldest first)

**Raises**: None

**Success Response**:
```python
{
    "status": "success",
    "tasks": [
        {
            "id": 1,
            "title": "Buy groceries",
            "description": "Milk, eggs, bread",
            "completed": false
        },
        {
            "id": 2,
            "title": "Call doctor",
            "description": "",
            "completed": true
        }
    ]
}
```

**Edge Cases**:
- Empty task list returns empty list: `{"status": "success", "tasks": []}`

**Side Effects**: None

**Reversible**: N/A (read-only operation)

---

#### 3. update_task(task_id: int, title: str = None, description: str = None) -> Task

Updates an existing task's title and/or description.

**Input Parameters**:
- `task_id` (int, required): ID of task to update. Must be positive integer.
- `title` (str, optional): New title for the task. If None, title unchanged.
- `description` (str, optional): New description for the task. If None, description unchanged.

**Returns**: Updated `Task` object

**Raises**:
- `ValueError`: If task_id is not positive integer
- `ValueError`: If title is not empty string but contains only whitespace
- `KeyError`: If task_id does not exist

**Success Response**:
```python
{
    "status": "success",
    "task": {
        "id": 1,
        "title": "New Title",
        "description": "New Description",
        "completed": false
    }
}
```

**Error Responses**:
```python
# Task not found
{"status": "error", "message": "Task 999 not found"}

# Invalid ID
{"status": "error", "message": "Task ID must be positive"}

# Invalid title
{"status": "error", "message": "Task title cannot be empty"}
```

**Side Effects**:
- Modifies task in task list
- Records operation in undo history with previous state

**Reversible**: Yes - `undo()` restores previous title/description

---

#### 4. delete_task(task_id: int) -> None

Deletes a task from the task list.

**Input Parameters**:
- `task_id` (int, required): ID of task to delete. Must be positive integer.

**Returns**: None (on success)

**Raises**:
- `ValueError`: If task_id is not positive integer
- `KeyError`: If task_id does not exist

**Success Response**:
```python
{
    "status": "success",
    "message": "Task 1 deleted"
}
```

**Error Responses**:
```python
# Task not found
{"status": "error", "message": "Task 999 not found"}

# Invalid ID
{"status": "error", "message": "Task ID must be positive"}
```

**Side Effects**:
- Removes task from task list
- Records operation in undo history with deleted task state

**Reversible**: Yes - `undo()` restores the deleted task

---

#### 5. mark_complete(task_id: int) -> Task

Marks a task as completed.

**Input Parameters**:
- `task_id` (int, required): ID of task to mark complete. Must be positive integer.

**Returns**: Updated `Task` object with `completed = True`

**Raises**:
- `ValueError`: If task_id is not positive integer
- `KeyError`: If task_id does not exist

**Success Response**:
```python
{
    "status": "success",
    "task": {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completed": true
    }
}
```

**Error Responses**:
```python
# Task not found
{"status": "error", "message": "Task 999 not found"}

# Invalid ID
{"status": "error", "message": "Task ID must be positive"}
```

**Side Effects**:
- Sets task's `completed` attribute to True
- Records operation in undo history with previous state

**Reversible**: Yes - `undo()` reverts to incomplete (False)

---

#### 6. undo() -> None

Reverses the most recent operation.

**Input Parameters**: None

**Returns**: None (on success)

**Raises**:
- `IndexError`: If no operations to undo (history empty)

**Success Response**:
```python
{
    "status": "success",
    "message": "Undid: add_task (Task 1)"
}
```

**Error Response**:
```python
{
    "status": "error",
    "message": "No operations to undo"
}
```

**Side Effects**:
- Reverts state change from most recent operation
- Removes operation from history stack

**Reversible**: N/A (undo operation itself is not reversible)

---

## Data Model: Task

### Task Object

```python
class Task:
    """Represents a single todo item."""
    def __init__(self, task_id: int, title: str, description: str, completed: bool):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def to_dict(self) -> dict:
        """Convert task to dictionary for display/serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
```

---

## CLI Integration Notes

### Input Flow

1. CLI displays menu options
2. User enters choice (e.g., "1" for add, "2" for view)
3. CLI collects required parameters
4. CLI validates basic input format (e.g., numeric for ID)
5. CLI calls appropriate TaskManager method
6. TaskManager returns success/error response
7. CLI displays result to user

### Error Handling

- CLI catches ValueError and KeyError from TaskManager
- CLI displays error messages returned by TaskManager
- CLI returns to main menu on error (does not exit)

### Display Format

Tasks are displayed in user-friendly format:
```
[ ] ID: 1 - Buy groceries
    Description: Milk, eggs, bread

[x] ID: 2 - Call doctor
    Description: Schedule annual checkup
```

- `[ ]` indicates incomplete task
- `[x]` indicates completed task

---

## Summary

All operations defined with:
- Clear input/output contracts
- Error handling and edge cases
- Reversibility support
- Integration notes for CLI layer
