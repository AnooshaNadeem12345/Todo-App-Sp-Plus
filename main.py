"""
Main entry point for the Todo Console Application.
"""

# Handle both direct execution and module execution
try:
    # For when run as a module: python -m src.main
    from .repository import TaskRepository
    from .cli import TodoCLI
except ImportError:
    # For when run directly: python src/main.py
    from repository import TaskRepository
    from cli import TodoCLI


def main():
    """
    Main function to initialize the repository and run the CLI loop.
    """
    # Initialize the task repository
    repository = TaskRepository()

    # Initialize the CLI with the repository
    cli = TodoCLI(repository)

    # Run the CLI loop
    cli.run()


if __name__ == "__main__":
    main()