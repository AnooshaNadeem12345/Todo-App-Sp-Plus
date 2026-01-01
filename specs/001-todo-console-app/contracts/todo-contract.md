# API Contract: Todo Console Application

## Overview
This document defines the functional contracts for the todo console application. Since this is a console application, the "API" refers to the functional interfaces between modules.

## Core Interfaces

### Task Model Contract
```python
@dataclass
class Task:
    id: int          # Unique identifier (auto-incremented)
    title: str       # Required task title
    description: Optional[str]  # Optional task description
    completed: bool  # Completion status (default: False)
```

### Repository Interface Contract

#### `create_task(title: str, description: Optional[str] = None) -> Task`
- **Purpose**: Creates a new task with a unique ID
- **Precondition**: title is not empty or only whitespace
- **Postcondition**: A new Task is added to storage with a unique auto-generated ID
- **Returns**: The created Task object with assigned ID
- **Errors**: ValueError if title is empty

#### `get_task(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieves a task by its ID
- **Precondition**: task_id exists in storage
- **Returns**: Task object if found, None otherwise

#### `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool`
- **Purpose**: Updates an existing task's details
- **Precondition**: task_id exists in storage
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

### CLI Interface Contract

#### Menu Options
The CLI presents users with numbered options:
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

#### Input Validation
- All ID inputs must be valid integers
- Title inputs must not be empty
- Invalid inputs result in error messages and return to menu

#### Error Handling
- Invalid task IDs result in "Task not found" messages
- Empty titles result in "Title cannot be empty" messages
- Invalid menu choices result in "Invalid choice" messages
- All errors allow users to try again without exiting the application