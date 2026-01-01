"""
CLI module for the Todo Console Application.
Implements the console user interface and menu system.
"""

from typing import Optional, List

# Handle both direct execution and module execution
try:
    # For when run as a module: python -m src.main
    from .repository import TaskRepository
except ImportError:
    # For when run directly: python src/main.py
    from repository import TaskRepository


class TodoCLI:
    """
    Command-line interface for the Todo Console Application.
    """

    def __init__(self, repository: TaskRepository):
        """
        Initialize the CLI with a task repository.

        Args:
            repository: The task repository to use
        """
        self.repository = repository

    def display_menu(self):
        """Display the main menu options."""
        print("\nOptions:")
        print("1. Add Task")
        print("2. Add Recurring Task")
        print("3. List Tasks")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Toggle Task Status")
        print("7. Search Tasks")
        print("8. Filter Tasks")
        print("9. Sort Tasks")
        print("10. Exit")

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("\nEnter your choice: ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nOperation cancelled by user.")
            return "10"  # Return exit option

    def add_task(self):
        """Handle adding a new task."""
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        description_input = input("Enter task description (optional): ")
        description = description_input.strip() if description_input else None

        # Get due date and time
        due_date_input = input("Enter due date and time (YYYY-MM-DD HH:MM, optional): ").strip()
        due_date = due_date_input if due_date_input else None

        # Validate datetime format if provided
        if due_date:
            try:
                from datetime import datetime
                datetime.strptime(due_date, "%Y-%m-%d %H:%M")
            except ValueError:
                print("Error: Invalid datetime format. Please use YYYY-MM-DD HH:MM.")
                return

        # Get priority
        priority_input = input("Enter priority (High/Medium/Low, default: Medium): ").strip()
        priority = priority_input if priority_input else "Medium"

        if priority and priority not in ["High", "Medium", "Low"]:
            print("Error: Invalid priority. Please enter High, Medium, or Low.")
            return
        elif not priority:
            priority = "Medium"

        # Get tags
        tags_input = input("Enter tags (comma-separated, optional): ").strip()
        tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []

        try:
            task = self.repository.create_task(title, description, due_date, priority, tags)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def add_recurring_task(self):
        """Handle adding a recurring task."""
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        description_input = input("Enter task description (optional): ")
        description = description_input.strip() if description_input else None

        # Get due date and time
        due_date_input = input("Enter due date and time (YYYY-MM-DD HH:MM, optional): ").strip()
        due_date = due_date_input if due_date_input else None

        # Validate datetime format if provided
        if due_date:
            try:
                from datetime import datetime
                datetime.strptime(due_date, "%Y-%m-%d %H:%M")
            except ValueError:
                print("Error: Invalid datetime format. Please use YYYY-MM-DD HH:MM.")
                return

        # Get priority
        priority_input = input("Enter priority (High/Medium/Low, default: Medium): ").strip()
        priority = priority_input if priority_input else "Medium"

        if priority and priority not in ["High", "Medium", "Low"]:
            print("Error: Invalid priority. Please enter High, Medium, or Low.")
            return
        elif not priority:
            priority = "Medium"

        # Get tags
        tags_input = input("Enter tags (comma-separated, optional): ").strip()
        tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []

        # Get recurrence pattern
        recurrence_input = input("Enter recurrence pattern (daily/weekly/monthly, optional): ").strip().lower()
        recurrence_pattern = recurrence_input if recurrence_input else None

        if recurrence_pattern and recurrence_pattern not in ["daily", "weekly", "monthly"]:
            print("Error: Invalid recurrence pattern. Please enter daily, weekly, or monthly.")
            return

        try:
            task = self.repository.create_task(title, description, due_date, priority, tags, recurrence_pattern)
            print(f"Recurring task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def list_tasks(self, tasks: List = None):
        """Handle listing all tasks."""
        if tasks is None:
            tasks = self.repository.list_tasks()

        if not tasks:
            print("\nNo tasks found.")
            return

        print("\nID  | Title         | Status | Due Date     | Priority | Tags      | Recur")
        print("----|---------------|--------|--------------|----------|-----------|------")
        for task in tasks:
            status = "●" if task.completed else "○"
            due_date = task.due_date if task.due_date else ""
            tags_str = ", ".join(task.tags) if task.tags else ""
            recurrence_indicator = "⮌" if task.recurrence_pattern else ""
            print(f"{task.id:<3} | {task.title:<13} | {status:<6} | {due_date:<12} | {task.priority:<8} | {tags_str:<9} | {recurrence_indicator}")

    def update_task(self):
        """Handle updating an existing task."""
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        # Check if task exists
        existing_task = self.repository.get_task(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current title: {existing_task.title}")
        new_title = input("Enter new title (or press Enter to keep current): ").strip()

        print(f"Current description: {existing_task.description or ''}")
        new_description = input("Enter new description (or press Enter to keep current): ").strip()

        print(f"Current due date: {existing_task.due_date or ''}")
        new_due_date = input("Enter new due date and time (YYYY-MM-DD HH:MM, or press Enter to keep current): ").strip()

        if new_due_date:
            try:
                from datetime import datetime
                datetime.strptime(new_due_date, "%Y-%m-%d %H:%M")
            except ValueError:
                print("Error: Invalid datetime format. Please use YYYY-MM-DD HH:MM.")
                return

        print(f"Current priority: {existing_task.priority}")
        new_priority = input("Enter new priority (High/Medium/Low, or press Enter to keep current): ").strip()

        if new_priority and new_priority not in ["High", "Medium", "Low"]:
            print("Error: Invalid priority. Please enter High, Medium, or Low.")
            return

        print(f"Current tags: {', '.join(existing_task.tags) if existing_task.tags else ''}")
        new_tags_input = input("Enter new tags (comma-separated, or press Enter to keep current): ").strip()
        new_tags = [tag.strip() for tag in new_tags_input.split(",")] if new_tags_input else None

        print(f"Current recurrence pattern: {existing_task.recurrence_pattern or 'None'}")
        new_recurrence_input = input("Enter new recurrence pattern (daily/weekly/monthly, or press Enter to keep current): ").strip().lower()
        new_recurrence_pattern = new_recurrence_input if new_recurrence_input else None

        if new_recurrence_pattern and new_recurrence_pattern not in ["daily", "weekly", "monthly"]:
            print("Error: Invalid recurrence pattern. Please enter daily, weekly, or monthly.")
            return

        # Prepare update parameters
        title_to_update = new_title if new_title else None
        description_to_update = new_description if new_description else None
        due_date_to_update = new_due_date if new_due_date else None
        priority_to_update = new_priority if new_priority else None
        tags_to_update = new_tags if new_tags_input else None
        recurrence_pattern_to_update = new_recurrence_pattern if new_recurrence_input else None

        # If user pressed Enter without typing anything, don't update that field
        if new_title == "":
            title_to_update = existing_task.title
        if new_description == "":
            description_to_update = existing_task.description
        if new_due_date == "":
            due_date_to_update = existing_task.due_date
        if new_priority == "":
            priority_to_update = existing_task.priority
        if new_tags_input == "":
            tags_to_update = existing_task.tags
        if new_recurrence_input == "":
            recurrence_pattern_to_update = existing_task.recurrence_pattern

        try:
            success = self.repository.update_task(
                task_id, title_to_update, description_to_update,
                due_date_to_update, priority_to_update, tags_to_update, recurrence_pattern_to_update
            )
            if success:
                print("Task updated successfully.")
            else:
                print("Error: Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        success = self.repository.delete_task(task_id)
        if success:
            print("Task deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def toggle_task_status(self):
        """Handle toggling a task's completion status."""
        try:
            task_id = int(input("Enter task ID to toggle: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        success = self.repository.toggle_task_status(task_id)
        if success:
            task = self.repository.get_task(task_id)
            status = "completed" if task.completed else "incomplete"
            print(f"Task status updated to {status}.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def search_tasks(self):
        """Handle searching tasks by keyword."""
        keyword = input("Enter search keyword: ").strip()

        if not keyword:
            print("Error: Search keyword cannot be empty.")
            return

        results = self.repository.search_tasks(keyword)
        print(f"\nSearch results for '{keyword}':")
        self.list_tasks(results)

    def filter_tasks(self):
        """Handle filtering tasks by criteria."""
        print("Filter options:")
        print("1. By status (completed/incomplete)")
        print("2. By priority (High/Medium/Low)")
        print("3. By due date range")

        try:
            filter_choice = input("Select filter option (1-3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nOperation cancelled by user.")
            return

        if filter_choice == "1":
            status_input = input("Show completed tasks? (y/n): ").strip().lower()
            if status_input in ['y', 'yes']:
                status = True
            elif status_input in ['n', 'no']:
                status = False
            else:
                print("Error: Invalid input. Please enter 'y' or 'n'.")
                return
            results = self.repository.filter_tasks(status=status)
        elif filter_choice == "2":
            priority = input("Enter priority (High/Medium/Low): ").strip()
            if priority not in ["High", "Medium", "Low"]:
                print("Error: Invalid priority. Please enter High, Medium, or Low.")
                return
            results = self.repository.filter_tasks(priority=priority)
        elif filter_choice == "3":
            start_date = input("Enter start date (YYYY-MM-DD): ").strip()
            end_date = input("Enter end date (YYYY-MM-DD): ").strip()

            try:
                from datetime import datetime
                datetime.strptime(start_date, "%Y-%m-%d")
                datetime.strptime(end_date, "%Y-%m-%d")
            except ValueError:
                print("Error: Invalid date format. Please use YYYY-MM-DD.")
                return

            results = self.repository.filter_tasks(due_date_range=(start_date, end_date))
        else:
            print("Error: Invalid filter option.")
            return

        print(f"\nFilter results:")
        self.list_tasks(results)

    def sort_tasks(self):
        """Handle sorting tasks by criteria."""
        print("Sort options:")
        print("1. By due date")
        print("2. By priority")
        print("3. By title")
        print("4. By creation ID")
        print("5. By status")

        try:
            sort_choice = input("Select sort option (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nOperation cancelled by user.")
            return

        sort_options = {
            "1": "due_date",
            "2": "priority",
            "3": "title",
            "4": "id",
            "5": "status"
        }

        if sort_choice in sort_options:
            sort_by = sort_options[sort_choice]
            results = self.repository.sort_tasks(sort_by)
            print(f"\nTasks sorted by {sort_by}:")
            self.list_tasks(results)
        else:
            print("Error: Invalid sort option.")
            return

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Advanced Todo Console Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.add_recurring_task()
            elif choice == "3":
                self.list_tasks()
            elif choice == "4":
                self.update_task()
            elif choice == "5":
                self.delete_task()
            elif choice == "6":
                self.toggle_task_status()
            elif choice == "7":
                self.search_tasks()
            elif choice == "8":
                self.filter_tasks()
            elif choice == "9":
                self.sort_tasks()
            elif choice == "10":
                print("Goodbye!")
                break
            else:
                print("Error: Invalid choice. Please enter a number between 1 and 10.")