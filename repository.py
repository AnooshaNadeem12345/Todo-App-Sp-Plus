"""
Repository module for the Todo Console Application.
Implements in-memory storage with dictionary for O(1) access.
"""

from typing import Dict, List, Optional

# Handle both direct execution and module execution
try:
    # For when run as a module: python -m src.main
    from .models import Task
except ImportError:
    # For when run directly: python src/main.py
    from models import Task


class TaskRepository:
    """
    Repository class for managing Task objects in memory.
    
    Uses a dictionary mapping task IDs to Task objects for O(1) average
    time complexity for lookups, insertions, and deletions.
    """
    
    def __init__(self):
        """Initialize the repository with an empty dictionary and next ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with a unique ID.
        
        Args:
            title: Required task title
            description: Optional task description
            
        Returns:
            The created Task object with assigned ID
            
        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        task_id = self._next_id
        self._next_id += 1
        
        task = Task(id=task_id, title=title.strip(), description=description, completed=False)
        self._tasks[task_id] = task
        
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's details.
        
        Args:
            task_id: The ID of the task to update
            title: New title (if provided)
            description: New description (if provided)
            
        Returns:
            True if updated, False if task not found
        """
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()
        
        if description is not None:
            task.description = description
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from storage.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if deleted, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            List of all Task objects, sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda task: task.id)
    
    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id: The ID of the task to toggle
            
        Returns:
            True if toggled, False if task not found
        """
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        task.completed = not task.completed
        return True