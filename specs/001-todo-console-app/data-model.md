# Data Model: Todo Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29
**Purpose**: Define data structures and validation rules for task management

## Entity: Task

Represents a single todo item in the system.

### Attributes

| Name | Type | Required | Description | Validation Rules |
|-------|-------|-----------|-------------|-----------------|
| id | int | Yes | Unique identifier for the task | Auto-generated, positive integer, unique across all tasks |
| title | str | Yes | Brief description of the task | Non-empty string, stripped of whitespace |
| description | str | No | Detailed information about the task | Optional, can be empty string, stripped of whitespace |
| completed | bool | Yes | Completion status of the task | True if complete, False if incomplete, defaults to False on creation |

### State Transitions

```
┌─────────┐    add()    ┌─────────────────┐
│ None    │ ───────────> │ Task(completed  │
│         │               │ = False)        │
└─────────┘              └─────────────────┘
                               │
                               │ complete()
                               │
                               ▼
                        ┌─────────────────┐
                        │ Task(completed  │
                        │ = True)         │
                        └─────────────────┘
```

**Notes**:
- Tasks are created with `completed = False`
- Marking complete is one-way transition (no uncomplete in MVP scope)
- Reversibility achieved via undo operations, not state transitions

### Invariants

1. **ID Uniqueness**: No two tasks may have the same ID
2. **ID Positivity**: ID must be a positive integer (> 0)
3. **Title Non-Empty**: Title must contain at least one non-whitespace character
4. **Completion Boolean**: `completed` must be either True or False

## Collection: Task List

In-memory collection storing all tasks during application runtime.

### Structure

```
tasks: List[Task] - Ordered list of Task objects by creation order
id_index: Dict[int, int] - Mapping from task ID to index in tasks list for O(1) lookup
```

### Operations

| Operation | Time Complexity | Notes |
|-----------|-----------------|--------|
| Add task | O(1) | Append to list, add to index |
| Get by ID | O(1) | Dictionary lookup |
| Update by ID | O(1) | Dictionary lookup + list update |
| Delete by ID | O(n) | Dictionary lookup + list removal + index rebuild |
| View all | O(n) | Iterate through list |

### Reversibility History

```
history: List[HistoryRecord] - Stack of operations for undo functionality

HistoryRecord:
  - action: str (add/update/delete/complete)
  - task_id: int (affected task ID)
  - previous_state: Optional[Task] (task state before operation for undo)
  - timestamp: datetime
```

**Undo Strategy**:
- Pop most recent HistoryRecord
- Reverse the action based on stored previous_state
- For delete: restore task from previous_state
- For update: restore previous state values
- For add: remove the task
- For complete: revert to incomplete

## Validation Rules

### Task Creation

```python
def validate_task(title: str, description: str) -> bool:
    """Validates task data before creation."""
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty")
    # description is optional, can be empty
    return True
```

### Task Update

```python
def validate_update(task_id: int, new_title: str = None,
                  new_description: str = None) -> bool:
    """Validates task update parameters."""
    if new_title is not None and not new_title.strip():
        raise ValueError("Task title cannot be empty")
    if task_id <= 0:
        raise ValueError("Task ID must be positive")
    return True
```

### Task ID Validation

```python
def validate_task_id(task_id: str) -> int:
    """Validates and converts task ID from user input."""
    if not task_id.isdigit():
        raise ValueError("Task ID must be a number")
    id_num = int(task_id)
    if id_num <= 0:
        raise ValueError("Task ID must be positive")
    return id_num
```

## Data Lifecycle

```
┌──────────┐    Create    ┌──────────────┐    View/Modify    ┌──────────┐
│ Input    │ ──────────> │ Task Objects │ ──────────────> │ Display  │
│ Data     │              │ (in-memory) │                 │ to User  │
└──────────┘              └──────────────┘                 └──────────┘
                                │
                                │ Exit App
                                ▼
                         ┌──────────────┐
                         │ Lost Forever │
                         │ (no persist) │
                         └──────────────┘
```

**Key Constraint**: All task data is transient and lost when application terminates (FR-011, FR-012)

## Memory Estimation

Assuming 100 tasks with average title length of 30 chars and description of 100 chars:

- Per task: ~200 bytes (including overhead)
- Total for 100 tasks: ~20 KB
- History stack (assuming 50 operations): ~10 KB
- **Total memory**: ~30 KB (well within single-user constraints)

## Summary

Data model is intentionally simple:
- Single entity (Task) with 4 attributes
- In-memory storage only
- Clear validation rules
- Built-in undo support through history tracking
- No external dependencies
- Minimal memory footprint
