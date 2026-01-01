# Enhanced Todo Console Application

A console-based todo application that allows users to manage tasks with organization and usability features. The application includes both Basic and Intermediate level features:

## Basic Features:
- Add tasks with title and optional description
- View all tasks with status indicators
- Update existing tasks
- Delete tasks
- Toggle task completion status

## Intermediate Features:
- Add optional due dates to tasks (format: YYYY-MM-DD)
- Assign priority levels (High/Medium/Low) to tasks
- Add tags for categorization
- Search tasks by keyword in title, description, or tags
- Filter tasks by status, priority, or due date range
- Sort tasks by due date, priority, title, or creation order
- Enhanced task display with all new attributes

## Setup

1. Ensure you have Python 3.13+ installed
2. Clone or download this repository
3. Navigate to the project directory

## Usage

Run the application using:
```bash
python src/main.py
```

Or with UV (if installed):
```bash
uv run src/main.py
```

## Features

1. **Add Task**: Create a new task with a title, optional description, due date, priority, and tags
2. **List Tasks**: View all tasks with their ID, title, status (●/○), due date, priority, and tags
3. **Update Task**: Modify an existing task by specifying its ID
4. **Delete Task**: Remove a task by specifying its ID
5. **Toggle Task Status**: Mark a task as complete/incomplete by specifying its ID
6. **Search Tasks**: Find tasks by keyword in title, description, or tags
7. **Filter Tasks**: Show tasks by status, priority, or due date range
8. **Sort Tasks**: Order tasks by due date, priority, title, or creation order
9. **Exit**: Quit the application

## Architecture

The application follows a modular design:
- `models.py`: Contains the extended Task dataclass definition with due_date, priority, and tags
- `repository.py`: Handles in-memory storage and extended task operations (search, filter, sort)
- `cli.py`: Implements the enhanced console user interface and menu system
- `main.py`: Entry point that initializes the repository and starts the CLI loop

## Demo Session

```
$ python src/main.py
Welcome to the Enhanced Todo Console Application!

Options:
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Search Tasks
7. Filter Tasks
8. Sort Tasks
9. Exit

Enter your choice: 1
Enter task title: Prepare project proposal
Enter task description (optional): Write and review the Q3 project proposal
Enter due date (YYYY-MM-DD, optional): 2026-01-15
Enter priority (High/Medium/Low, default: Medium): High
Enter tags (comma-separated, optional): work, urgent, proposal
Task added successfully with ID: 1

Enter your choice: 2
ID  | Title                | Status | Due Date   | Priority | Tags
----|----------------------|--------|------------|----------|------------------
1   | Prepare project      | ○      | 2026-01-15 | High     | work, urgent, prop
    | proposal             |        |            |          | osal

Enter your choice: 6
Enter search keyword: proposal
Search results for 'proposal':
ID  | Title                | Status | Due Date   | Priority | Tags
----|----------------------|--------|------------|----------|------------------
1   | Prepare project      | ○      | 2026-01-15 | High     | work, urgent, prop
    | proposal             |        |            |          | osal

Enter your choice: 8
Sort options:
1. By due date
2. By priority
3. By title
4. By creation ID
5. By status
Select sort option (1-5): 2
Tasks sorted by priority:
ID  | Title                | Status | Due Date   | Priority | Tags
----|----------------------|--------|------------|----------|------------------
1   | Prepare project      | ○      | 2026-01-15 | High     | work, urgent, prop
    | proposal             |        |            |          | osal

Enter your choice: 9
Goodbye!
```