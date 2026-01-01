"""
Main entry point for the Todo Console Application.
"""

# Handle both direct execution and module execution
try:
    # For when run as a module: python -m src.main
    from .repository import TaskRepository
    from .cli import TodoCLI
    from .notifications import check_and_notify_overdue_tasks, send_notification
except ImportError:
    # For when run directly: python src/main.py
    from repository import TaskRepository
    from cli import TodoCLI
    from notifications import check_and_notify_overdue_tasks, send_notification


def main():
    """
    Main function to initialize the repository and run the CLI loop.
    """
    # Initialize the task repository
    repository = TaskRepository()

    # Check for recurring tasks and generate new instances if needed
    new_instances = repository.check_recurring_tasks()
    if new_instances:
        print(f"Generated {len(new_instances)} new recurring task instances.")

    # Check for overdue tasks and send notifications
    overdue_tasks = repository.check_overdue_tasks()
    if overdue_tasks:
        print(f"Detected {len(overdue_tasks)} overdue tasks.")
        for task in overdue_tasks:
            send_notification(task, "overdue")

    # Initialize the CLI with the repository
    cli = TodoCLI(repository)

    # Run the CLI loop
    cli.run()


if __name__ == "__main__":
    main()