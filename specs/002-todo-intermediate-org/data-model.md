# Data Model: Todo App – Intermediate Level (Organization & Usability)

## Task Entity

### Attributes
- **id**: `int` - Unique identifier for the task (auto-incremented)
- **title**: `str` - Required title/description of what needs to be done
- **description**: `str | None` - Optional additional details about the task
- **completed**: `bool` - Status indicator (False = incomplete, True = complete)
- **due_date**: `str | None` - Optional due date in "YYYY-MM-DD" format
- **priority**: `str` - Priority level ("High" | "Medium" | "Low")
- **tags**: `list[str]` - List of tags for categorization

### Dataclass Definition
```python
from dataclasses import dataclass
from typing import Optional, List

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    due_date: Optional[str] = None  # Format: "YYYY-MM-DD"
    priority: str = "Medium"  # Values: "High", "Medium", "Low"
    tags: List[str] = None  # List of tags for categorization
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{self.priority}'")
```

## Repository Interface

### In-Memory Storage
- **Storage Type**: `dict[int, Task]` - Dictionary mapping task IDs to Task objects
- **Access Time**: O(1) average for lookups, insertions, and deletions
- **Auto-ID Generation**: Sequential integer IDs starting from 1

### Operations
- **Create**: Add a new Task object to the dictionary with an auto-generated ID
- **Read**: Retrieve a Task by its ID from the dictionary
- **Update**: Modify an existing Task's attributes in the dictionary
- **Delete**: Remove a Task from the dictionary by its ID
- **List All**: Return all Task objects in the dictionary
- **Toggle Status**: Change the completed status of a Task from True to False or vice versa
- **Search**: Find tasks containing a keyword in title, description, or tags
- **Filter**: Return tasks matching specific criteria (status, priority, due date range)
- **Sort**: Return tasks ordered by specified criteria (due date, priority, title, etc.)