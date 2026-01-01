"""
CLI module for the Todo Console Application.
Implements the console user interface and menu system.
"""

from typing import Optional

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
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Status")
        print("6. Exit")
    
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
            return "6"  # Return exit option
    
    def add_task(self):
        """Handle adding a new task."""
        title = input("Enter task title: ").strip()
        
        if not title:
            print("Error: Task title cannot be empty.")
            return
        
        description_input = input("Enter task description (optional): ")
        description = description_input.strip() if description_input else None
        
        try:
            task = self.repository.create_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def list_tasks(self):
        """Handle listing all tasks."""
        tasks = self.repository.list_tasks()
        
        if not tasks:
            print("\nNo tasks found.")
            return
        
        print("\nID  | Title         | Status | Description")
        print("----|---------------|--------|------------------------")
        for task in tasks:
            status = "●" if task.completed else "○"
            description = task.description if task.description else ""
            print(f"{task.id:<3} | {task.title:<13} | {status:<6} | {description}")
    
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
        
        # Prepare update parameters
        title_to_update = new_title if new_title else None
        description_to_update = new_description if new_description else None
        
        # If user pressed Enter without typing anything, don't update that field
        if new_title == "":
            title_to_update = existing_task.title
        if new_description == "":
            description_to_update = existing_task.description
        
        try:
            success = self.repository.update_task(task_id, title_to_update, description_to_update)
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
    
    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Console Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_status()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Error: Invalid choice. Please enter a number between 1 and 6.")