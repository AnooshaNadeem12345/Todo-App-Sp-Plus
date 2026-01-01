# Data Model: Todo Console Application

## Task Entity

### Attributes
- **id**: `int` - Unique identifier for the task (auto-incremented)
- **title**: `str` - Required title/description of what needs to be done
- **description**: `str | None` - Optional additional details about the task
- **completed**: `bool` - Status indicator (False = incomplete, True = complete)

### Dataclass Definition
```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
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