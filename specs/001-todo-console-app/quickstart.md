# Quick Start Guide: Todo Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29
**Purpose**: Quick setup and validation guide for developers

## Prerequisites

- Python 3.13 or higher
- Git (optional, for version control)
- Terminal/command prompt

## Project Setup (5 minutes)

### 1. Create Project Structure

```bash
# From repository root
mkdir -p src/models src/services src/cli tests
```

### 2. Create Entry Point

Create `src/main.py`:

```python
#!/usr/bin/env python3
"""Todo Console App - Entry Point"""

from cli.menu import run_menu

if __name__ == "__main__":
    run_menu()
```

### 3. Make Executable (Unix/Linux/macOS)

```bash
chmod +x src/main.py
```

## Development Setup (2 minutes)

### Running the Application

```bash
# From repository root
python src/main.py
```

The application will display a menu and await user input.

## Usage Examples

### Adding a Task

```
Main Menu
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Undo Last Action
7. Exit

Enter choice: 1

Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread

✓ Task added: ID 1 - Buy groceries
```

### Viewing Tasks

```
Main Menu
[... menu options ...]

Enter choice: 2

Tasks (2):
[ ] ID: 1 - Buy groceries
    Description: Milk, eggs, bread

[x] ID: 2 - Call doctor
    Description: Schedule annual checkup
```

### Updating a Task

```
Main Menu
[... menu options ...]

Enter choice: 3

Enter task ID to update: 1
Enter new title (leave blank to keep current): Buy food
Enter new description (leave blank to keep current): Milk, bread

✓ Task updated: ID 1 - Buy food
```

### Deleting a Task

```
Main Menu
[... menu options ...]

Enter choice: 4

Enter task ID to delete: 1

✓ Task deleted: ID 1 - Buy food
```

### Marking Task Complete

```
Main Menu
[... menu options ...]

Enter choice: 5

Enter task ID to mark complete: 2

✓ Task marked complete: ID 2 - Call doctor
```

### Undoing an Action

```
Main Menu
[... menu options ...]

Enter choice: 6

✓ Undid: delete_task (Task 1 - Buy food)
```

## Module Organization

```
src/
├── models/
│   └── task.py              # Task data class
├── services/
│   └── task_manager.py       # Task business logic + undo
├── cli/
│   └── menu.py              # Menu loop and user input
└── main.py                  # Application entry point
```

## Component Interaction Flow

```
┌─────────┐
│  main   │ Entry point
└────┬────┘
     │
     ▼
┌─────────┐
│  menu   │ Displays menu, collects input, calls manager
└────┬────┘
     │
     ▼
┌─────────────────┐
│ task_manager   │ Business logic, validation, undo tracking
└────┬──────────┘
     │
     ▼
┌─────────────────┐
│   task (model) │ Data structure
└─────────────────┘
```

## Key Implementation Notes

### Task Manager (src/services/task_manager.py)

- Maintains list of tasks and ID counter
- Provides CRUD operations
- Tracks undo history as stack
- Returns success/error responses

### CLI Menu (src/cli/menu.py)

- Displays menu options
- Collects and validates user input
- Calls TaskManager methods
- Displays results/errors

### Task Model (src/models/task.py)

- Simple data class with 4 attributes
- `to_dict()` method for display
- No business logic

## Testing Your Implementation

### Manual Validation (Recommended)

Follow these steps to verify all functionality:

1. **Add Task**: Create task with title and description
2. **View Tasks**: Verify task appears in list with `[ ]` status
3. **Mark Complete**: Mark task complete, verify `[x]` appears
4. **Update Task**: Change title/description, verify changes persist
5. **Delete Task**: Remove task, verify it no longer appears
6. **Undo**: Undo an operation, verify state reverted
7. **Edge Cases**:
   - Try to add task without title (expect error)
   - Try to update/delete non-existent ID (expect error)
   - Try to undo when no operations (expect error)

### Performance Validation

Create 100 tasks, then:
- View all tasks (should be < 3 seconds)
- Update a task by ID (should be < 1 second)
- Delete a task (should be < 1 second)

### Exit Behavior

1. Create multiple tasks
2. Exit application
3. Restart application
4. Tasks should NOT appear (in-memory only)

## Troubleshooting

### Import Errors

```bash
# Ensure you're running from repository root
python src/main.py

# If PYTHONPATH issues:
export PYTHONPATH="${PYTHONPATH}:$(pwd)"  # Unix/Linux/macOS
set PYTHONPATH=%PYTHONPATH%;%CD%            # Windows
```

### Module Not Found

Verify directory structure:
```
src/
├── models/
│   └── task.py
├── services/
│   └── task_manager.py
└── cli/
    └── menu.py
```

Each module should import correctly:
```python
# In src/services/task_manager.py
from models.task import Task
```

### Input Issues

If console input behaves unexpectedly, ensure:
- You're using Python 3.13+
- Terminal supports input() function
- No special characters in input path

## Development Workflow

1. Implement `Task` model first (src/models/task.py)
2. Implement `TaskManager` service (src/services/task_manager.py)
3. Implement CLI menu (src/cli/menu.py)
4. Create entry point (src/main.py)
5. Test manually with quick start examples above
6. Validate against spec requirements

## Success Criteria Validation

After implementation, verify:

- [ ] Add task in under 10 seconds from launch
- [ ] View 100 tasks in under 3 seconds
- [ ] Update/delete/complete task in under 5 seconds
- [ ] Clear feedback within 2 seconds
- [ ] Full cycle (4 tasks) in under 1 minute
- [ ] All operations reversible via undo
- [ ] No data persists after application exit
- [ ] Error messages are clear and actionable

## Next Steps

- Review `data-model.md` for detailed data structures
- Review `contracts/task-api.md` for API contracts
- Run `/sp.tasks` to generate implementation tasks
