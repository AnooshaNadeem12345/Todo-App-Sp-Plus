# API Contract: Todo App – Advanced Level (Intelligent Features)

## Overview
This document defines the functional contracts for the enhanced todo console application. Since this is a console application, the "API" refers to the functional interfaces between modules.

## Core Interfaces

### Task Model Contract
```python
@dataclass
class Task:
    id: int                    # Unique identifier (auto-incremented)
    title: str                 # Required task title
    description: Optional[str] # Optional task description
    completed: bool            # Completion status (default: False)
    due_date: Optional[str]    # Optional due date and time in "YYYY-MM-DD HH:MM" format
    priority: str              # Priority level ("High"/"Medium"/"Low", default: "Medium")
    tags: List[str]            # List of tags for categorization (default: [])
    recurrence_pattern: Optional[str]  # Recurrence pattern ("daily"/"weekly"/"monthly", default: None)
    last_generated: Optional[str]      # Date when last recurring instance was generated (default: None)
```

### Repository Interface Contract

#### `create_task(title: str, description: Optional[str] = None, due_date: Optional[str] = None, priority: str = "Medium", tags: Optional[List[str]] = None, recurrence_pattern: Optional[str] = None) -> Task`
- **Purpose**: Creates a new task with a unique ID and optional organizational attributes
- **Precondition**: title is not empty or only whitespace, priority is one of "High", "Medium", "Low", recurrence_pattern is valid if provided
- **Postcondition**: A new Task is added to storage with a unique auto-generated ID
- **Returns**: The created Task object with assigned ID
- **Errors**: ValueError if title is empty, priority is invalid, or recurrence_pattern is invalid

#### `get_task(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieves a task by its ID
- **Precondition**: task_id exists in storage
- **Returns**: Task object if found, None otherwise

#### `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None, due_date: Optional[str] = None, priority: Optional[str] = None, tags: Optional[List[str]] = None, recurrence_pattern: Optional[str] = None) -> bool`
- **Purpose**: Updates an existing task's details
- **Precondition**: task_id exists in storage, priority is valid if provided, recurrence_pattern is valid if provided
- **Postcondition**: Task details are updated if found
- **Returns**: True if updated, False if task not found

#### `delete_task(task_id: int) -> bool`
- **Purpose**: Removes a task from storage
- **Precondition**: task_id exists in storage
- **Postcondition**: Task is removed from storage
- **Returns**: True if deleted, False if task not found

#### `list_tasks() -> List[Task]`
- **Purpose**: Retrieves all tasks
- **Returns**: List of all Task objects, sorted by ID

#### `toggle_task_status(task_id: int) -> bool`
- **Purpose**: Toggles the completion status of a task
- **Precondition**: task_id exists in storage
- **Postcondition**: Task's completed status is flipped
- **Returns**: True if toggled, False if task not found

#### `search_tasks(keyword: str) -> List[Task]`
- **Purpose**: Find tasks containing a keyword in title, description, or tags
- **Precondition**: keyword is not empty
- **Returns**: List of Task objects containing the keyword in any searchable field

#### `filter_tasks(status: Optional[bool] = None, priority: Optional[str] = None, due_date_range: Optional[Tuple[str, str]] = None) -> List[Task]`
- **Purpose**: Return tasks matching specific criteria
- **Precondition**: priority is valid if provided, due_date_range is valid if provided
- **Returns**: List of Task objects matching all specified criteria

#### `sort_tasks(sort_by: str) -> List[Task]`
- **Purpose**: Return tasks ordered by specified criteria
- **Precondition**: sort_by is one of "due_date", "priority", "title", "id"
- **Returns**: List of Task objects sorted by the specified criteria

#### `check_recurring_tasks() -> List[Task]`
- **Purpose**: Identify tasks with recurrence patterns and generate new instances if needed
- **Postcondition**: New task instances created for recurring tasks that have passed their due date
- **Returns**: List of newly created recurring task instances

#### `check_overdue_tasks() -> List[Task]`
- **Purpose**: Identify tasks with past due dates for notification purposes
- **Returns**: List of tasks with due dates in the past that are not yet completed

### Notifications Module Contract

#### `send_notification(task: Task, notification_type: str) -> bool`
- **Purpose**: Send a browser or system notification for a task
- **Precondition**: task exists and notification_type is valid ("upcoming", "overdue")
- **Returns**: True if notification was sent successfully, False otherwise

### CLI Interface Contract

#### Menu Options
The CLI presents users with numbered options:
1. Add Task
2. Add Recurring Task
3. List Tasks
4. Update Task
5. Delete Task
6. Toggle Task Status
7. Search Tasks
8. Filter Tasks
9. Sort Tasks
10. Exit

#### Input Validation
- All ID inputs must be valid integers
- Title inputs must not be empty
- Due date inputs must follow "YYYY-MM-DD HH:MM" format
- Priority inputs must be "High", "Medium", or "Low"
- Recurrence pattern inputs must be "daily", "weekly", or "monthly"
- Invalid inputs result in error messages and return to menu

#### Error Handling
- Invalid task IDs result in "Task not found" messages
- Empty titles result in "Title cannot be empty" messages
- Invalid menu choices result in "Invalid choice" messages
- Invalid date formats result in "Invalid date format" messages
- Invalid priority values result in "Invalid priority" messages
- Invalid recurrence patterns result in "Invalid recurrence pattern" messages
- All errors allow users to try again without exiting the application