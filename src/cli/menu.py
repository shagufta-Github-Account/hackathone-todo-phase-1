"""CLI menu interface for Todo Console App."""

from services.task_manager import TaskManager


def _format_task(task: dict) -> str:
    """Format a task for display.

    Args:
        task: Task dictionary

    Returns:
        Formatted task string
    """
    status_marker = "[x]" if task["completed"] else "[ ]"
    title_line = f"{status_marker} ID: {task['id']} - {task['title']}"

    if task["description"]:
        desc_line = f"    Description: {task['description']}"
        return f"{title_line}\n{desc_line}"

    return title_line


def _display_menu() -> None:
    """Display</arg_key> main menu options."""
    print("\nMain Menu")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Undo Last Action")
    print("7. Exit")


def _view_tasks(manager: TaskManager) -> None:
    """Display all tasks or empty message.

    Args:
        manager: TaskManager instance
    """
    result = manager.get_all_tasks()

    if not result["tasks"]:
        print("\nNo tasks exist.")
        return

    print(f"\nTasks ({len(result['tasks'])}):")
    for task in result["tasks"]:
        print(_format_task(task))


def _add_task(manager: TaskManager) -> None:
    """Add a new task.

    Args:
        manager: TaskManager instance
    """
    print("\n--- Add Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty")
        return

    description = input("Enter task description (optional): ").strip()

    try:
        result = manager.add_task(title, description)
        task = result["task"]
        print(f"✓ Task added: ID {task['id']} - {task['title']}")
    except ValueError as e:
        print(f"Error: {e}")


def _update_task(manager: TaskManager) -> None:
    """Update an existing task.

    Args:
        manager: TaskManager instance
    """
    print("\n--- Update Task ---")
    task_id_input = input("Enter task ID to update: ").strip()

    if not task_id_input.isdigit():
        print("Error: Task ID must be a number")
        return

    task_id = int(task_id_input)
    new_title = input("Enter new title (leave blank to keep current): ").strip()
    new_desc = input("Enter new description (leave blank to keep current): ").strip()

    if not new_title and not new_desc:
        print("Error: No changes provided")
        return

    try:
        result = manager.update_task(
            task_id,
            title=new_title if new_title else None,
            description=new_desc if new_desc else None
        )
        task = result["task"]
        print(f"✓ Task updated: ID {task['id']} - {task['title']}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def _delete_task(manager: TaskManager) -> None:
    """Delete a task.

    Args:
        manager: TaskManager instance
    """
    print("\n--- Delete Task ---")
    task_id_input = input("Enter task ID to delete: ").strip()

    if not task_id_input.isdigit():
        print("Error: Task ID must be a number")
        return

    task_id = int(task_id_input)

    try:
        result = manager.delete_task(task_id)
        print(f"✓ {result['message']}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def _mark_complete(manager: TaskManager) -> None:
    """Mark a task as completed.

    Args:
        manager: TaskManager instance
    """
    print("\n--- Mark Task Complete ---")
    task_id_input = input("Enter task ID to mark complete: ").strip()

    if not task_id_input.isdigit():
        print("Error: Task ID must be a number")
        return

    task_id = int(task_id_input)

    try:
        result = manager.mark_complete(task_id)
        task = result["task"]
        print(f"✓ Task marked complete: ID {task['id']} - {task['title']}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def _undo(manager: TaskManager) -> None:
    """Undo the most recent operation.

    Args:
        manager: TaskManager instance
    """
    try:
        result = manager.undo()
        print(f"✓ {result['message']}")
    except IndexError as e:
        print(f"Error: {e}")


def run_menu() -> None:
    """Main menu loop for application."""
    manager = TaskManager()

    while True:
        _display_menu()

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            _add_task(manager)
        elif choice == "2":
            _view_tasks(manager)
        elif choice == "3":
            _update_task(manager)
        elif choice == "4":
            _delete_task(manager)
        elif choice == "5":
            _mark_complete(manager)
        elif choice == "6":
            _undo(manager)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
