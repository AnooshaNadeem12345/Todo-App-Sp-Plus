"""
Repository module for the Todo Console Application.
Implements in-memory storage with dictionary for O(1) access.
"""

from typing import Dict, List, Optional, Tuple
from datetime import datetime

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

    def create_task(self, title: str, description: Optional[str] = None, due_date: Optional[str] = None, priority: str = "Medium", tags: Optional[List[str]] = None, recurrence_pattern: Optional[str] = None) -> Task:
        """
        Create a new task with a unique ID.

        Args:
            title: Required task title
            description: Optional task description
            due_date: Optional due date in YYYY-MM-DD HH:MM format
            priority: Priority level (High/Medium/Low), default is Medium
            tags: Optional list of tags for categorization
            recurrence_pattern: Optional recurrence pattern (daily/weekly/monthly)

        Returns:
            The created Task object with assigned ID

        Raises:
            ValueError: If title is empty or priority is invalid
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        if priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{priority}'")

        if recurrence_pattern and recurrence_pattern not in ["daily", "weekly", "monthly"]:
            raise ValueError(f"Recurrence pattern must be one of 'daily', 'weekly', 'monthly', got '{recurrence_pattern}'")

        task_id = self._next_id
        self._next_id += 1

        task = Task(
            id=task_id,
            title=title.strip(),
            description=description,
            completed=False,
            due_date=due_date,
            priority=priority,
            tags=tags if tags is not None else [],
            recurrence_pattern=recurrence_pattern
        )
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

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, due_date: Optional[str] = None, priority: Optional[str] = None, tags: Optional[List[str]] = None, recurrence_pattern: Optional[str] = None) -> bool:
        """
        Update an existing task's details.

        Args:
            task_id: The ID of the task to update
            title: New title (if provided)
            description: New description (if provided)
            due_date: New due date (if provided)
            priority: New priority (if provided)
            tags: New tags (if provided)
            recurrence_pattern: New recurrence pattern (if provided)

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

        if due_date is not None:
            task.due_date = due_date

        if priority is not None:
            if priority not in ["High", "Medium", "Low"]:
                raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{priority}'")
            task.priority = priority

        if tags is not None:
            task.tags = tags

        if recurrence_pattern is not None:
            if recurrence_pattern and recurrence_pattern not in ["daily", "weekly", "monthly"]:
                raise ValueError(f"Recurrence pattern must be one of 'daily', 'weekly', 'monthly', got '{recurrence_pattern}'")
            task.recurrence_pattern = recurrence_pattern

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

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Find tasks containing a keyword in title, description, or tags.

        Args:
            keyword: The keyword to search for

        Returns:
            List of Task objects containing the keyword in any searchable field
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower()
        results = []

        for task in self._tasks.values():
            # Check title
            if keyword_lower in task.title.lower():
                results.append(task)
                continue

            # Check description
            if task.description and keyword_lower in task.description.lower():
                results.append(task)
                continue

            # Check tags
            if any(keyword_lower in tag.lower() for tag in task.tags):
                results.append(task)

        return results

    def filter_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None, due_date_range: Optional[Tuple[str, str]] = None) -> List[Task]:
        """
        Return tasks matching specific criteria.

        Args:
            status: Filter by completion status (True for complete, False for incomplete)
            priority: Filter by priority level ("High", "Medium", "Low")
            due_date_range: Filter by due date range (start_date, end_date)

        Returns:
            List of Task objects matching all specified criteria
        """
        results = list(self._tasks.values())

        # Filter by status
        if status is not None:
            results = [task for task in results if task.completed == status]

        # Filter by priority
        if priority is not None:
            results = [task for task in results if task.priority == priority]

        # Filter by due date range
        if due_date_range is not None:
            start_date_str, end_date_str = due_date_range
            try:
                start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
                end_date = datetime.strptime(end_date_str, "%Y-%m-%d")

                filtered_results = []
                for task in results:
                    if task.due_date:
                        try:
                            # Handle both date-only and datetime formats
                            if " " in task.due_date:  # datetime format
                                task_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                                task_date = task_datetime.date()
                            else:  # date-only format
                                task_date = datetime.strptime(task.due_date, "%Y-%m-%d").date()
                            
                            if start_date.date() <= task_date <= end_date.date():
                                filtered_results.append(task)
                        except ValueError:
                            # Skip tasks with invalid due dates
                            continue
                results = filtered_results
            except ValueError:
                # If date range is invalid, return empty list
                return []

        return results

    def sort_tasks(self, sort_by: str) -> List[Task]:
        """
        Return tasks ordered by specified criteria.

        Args:
            sort_by: Criteria to sort by ("due_date", "priority", "title", "id", "status")

        Returns:
            List of Task objects sorted by the specified criteria
        """
        if sort_by == "due_date":
            # Sort by due date, with tasks without due dates at the end
            return sorted(self._tasks.values(),
                         key=lambda task: (task.due_date is None, task.due_date))
        elif sort_by == "priority":
            # Define priority order: High > Medium > Low
            priority_order = {"High": 0, "Medium": 1, "Low": 2}
            return sorted(self._tasks.values(),
                         key=lambda task: priority_order.get(task.priority, 3))
        elif sort_by == "title":
            return sorted(self._tasks.values(), key=lambda task: task.title.lower())
        elif sort_by == "id":
            return sorted(self._tasks.values(), key=lambda task: task.id)
        elif sort_by == "status":
            # Sort by completion status (incomplete first)
            return sorted(self._tasks.values(), key=lambda task: task.completed)
        else:
            # Default to sorting by ID
            return sorted(self._tasks.values(), key=lambda task: task.id)

    def check_recurring_tasks(self) -> List[Task]:
        """
        Identify tasks with recurrence patterns and generate new instances if needed.
        
        Returns:
            List of newly created recurring task instances
        """
        from datetime import date
        new_instances = []
        
        # Get today's date for comparison
        today = date.today()
        
        for task in self._tasks.values():
            if task.recurrence_pattern and not task.completed:
                # Parse the due date to get the date part
                if task.due_date:
                    try:
                        # Handle both date-only and datetime formats
                        if " " in task.due_date:  # datetime format
                            due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                            due_date = due_datetime.date()
                        else:  # date-only format
                            due_date = datetime.strptime(task.due_date, "%Y-%m-%d").date()
                        
                        # Check if the due date has passed
                        if due_date < today:
                            # Generate a new instance based on the recurrence pattern
                            new_task = self._generate_new_instance(task)
                            if new_task:
                                new_instances.append(new_task)
                                
                                # Update the last_generated field of the original task
                                task.last_generated = today.strftime("%Y-%m-%d")
                    except ValueError:
                        # Skip tasks with invalid due dates
                        continue
        
        return new_instances

    def _generate_new_instance(self, recurring_task: Task) -> Optional[Task]:
        """
        Generate a new instance of a recurring task based on its pattern.
        
        Args:
            recurring_task: The recurring task template
            
        Returns:
            New task instance or None if generation failed
        """
        from datetime import datetime, timedelta
        import calendar
        
        # Calculate the next due date based on the recurrence pattern
        next_due_date = None
        if recurring_task.due_date:
            try:
                if " " in recurring_task.due_date:  # datetime format
                    due_datetime = datetime.strptime(recurring_task.due_date, "%Y-%m-%d %H:%M")
                    current_date = due_datetime.date()
                    current_time = due_datetime.time()
                else:  # date-only format
                    current_date = datetime.strptime(recurring_task.due_date, "%Y-%m-%d").date()
                    current_time = None
                
                if recurring_task.recurrence_pattern == "daily":
                    next_date = current_date + timedelta(days=1)
                elif recurring_task.recurrence_pattern == "weekly":
                    next_date = current_date + timedelta(weeks=1)
                elif recurring_task.recurrence_pattern == "monthly":
                    # Calculate the next month, handling month-end edge cases
                    if current_date.month == 12:
                        next_month = 1
                        next_year = current_date.year + 1
                    else:
                        next_month = current_date.month + 1
                        next_year = current_date.year
                    
                    # Handle day overflow (e.g., Jan 31 -> Feb 31 doesn't exist)
                    try:
                        next_date = current_date.replace(year=next_year, month=next_month)
                    except ValueError:
                        # If the day doesn't exist in the next month, use the last day of that month
                        next_date = current_date.replace(year=next_year, month=next_month, day=1)
                        next_date = next_date.replace(day=calendar.monthrange(next_year, next_month)[1])
                else:
                    # Unknown recurrence pattern
                    return None
                
                # Create the new due date string
                if current_time:
                    next_due_date = f"{next_date.strftime('%Y-%m-%d')} {current_time.strftime('%H:%M')}"
                else:
                    next_due_date = next_date.strftime('%Y-%m-%d')
            except ValueError:
                # Invalid date format
                return None
        
        # Create a new task instance
        new_task_id = self._next_id
        self._next_id += 1
        
        new_task = Task(
            id=new_task_id,
            title=recurring_task.title,
            description=recurring_task.description,
            completed=False,  # New instances are not completed
            due_date=next_due_date,
            priority=recurring_task.priority,
            tags=recurring_task.tags.copy(),  # Copy the tags
            recurrence_pattern=recurring_task.recurrence_pattern  # Preserve the recurrence pattern
        )
        
        # Add the new task to the repository
        self._tasks[new_task_id] = new_task
        
        return new_task

    def check_overdue_tasks(self) -> List[Task]:
        """
        Identify tasks with past due dates for notification purposes.
        
        Returns:
            List of overdue tasks
        """
        from datetime import datetime
        overdue_tasks = []
        current_datetime = datetime.now()
        
        for task in self._tasks.values():
            if task.due_date and not task.completed:
                try:
                    # Handle both date-only and datetime formats
                    if " " in task.due_date:  # datetime format
                        due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    else:  # date-only format (default to end of day)
                        due_date = datetime.strptime(task.due_date, "%Y-%m-%d").date()
                        due_datetime = datetime.combine(due_date, datetime.max.time().replace(hour=23, minute=59, second=59))
                    
                    # Check if the task is overdue
                    if due_datetime < current_datetime:
                        overdue_tasks.append(task)
                except ValueError:
                    # Skip tasks with invalid due dates
                    continue
        
        return overdue_tasks