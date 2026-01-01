# API Contract: Todo App – Intermediate Level (Organization & Usability)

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
    due_date: Optional[str]    # Optional due date in "YYYY-MM-DD" format
    priority: str              # Priority level ("High"/"Medium"/"Low", default: "Medium")
    tags: List[str]            # List of tags for categorization (default: [])
```

### Repository Interface Contract

#### `create_task(title: str, description: Optional[str] = None, due_date: Optional[str] = None, priority: str = "Medium", tags: Optional[List[str]] = None) -> Task`
- **Purpose**: Creates a new task with a unique ID and optional organizational attributes
- **Precondition**: title is not empty or only whitespace, priority is one of "High", "Medium", "Low"
- **Postcondition**: A new Task is added to storage with a unique auto-generated ID
- **Returns**: The created Task object with assigned ID
- **Errors**: ValueError if title is empty or priority is invalid

#### `get_task(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieves a task by its ID
- **Precondition**: task_id exists in storage
- **Returns**: Task object if found, None otherwise

#### `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None, due_date: Optional[str] = None, priority: Optional[str] = None, tags: Optional[List[str]] = None) -> bool`
- **Purpose**: Updates an existing task's details
- **Precondition**: task_id exists in storage, priority is valid if provided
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

### CLI Interface Contract

#### Menu Options
The CLI presents users with numbered options:
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Search Tasks
7. Filter Tasks
8. Sort Tasks
9. Exit

#### Input Validation
- All ID inputs must be valid integers
- Title inputs must not be empty
- Due date inputs must follow "YYYY-MM-DD" format
- Priority inputs must be "High", "Medium", or "Low"
- Invalid inputs result in error messages and return to menu

#### Error Handling
- Invalid task IDs result in "Task not found" messages
- Empty titles result in "Title cannot be empty" messages
- Invalid menu choices result in "Invalid choice" messages
- Invalid date formats result in "Invalid date format" messages
- Invalid priority values result in "Invalid priority" messages
- All errors allow users to try again without exiting the application