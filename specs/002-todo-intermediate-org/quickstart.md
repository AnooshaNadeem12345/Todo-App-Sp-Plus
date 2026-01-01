# Quickstart Guide: Todo App – Intermediate Level (Organization & Usability)

## Setup

1. Ensure you have Python 3.13+ and UV installed on your system
2. Clone or download the repository
3. Navigate to the project root directory
4. Install dependencies using UV:
   ```bash
   uv sync
   ```
   or if you're just running without a virtual environment:
   ```bash
   uv run src/main.py
   ```

## Running the Application

To start the enhanced todo application:

```bash
uv run src/main.py
```

## Using the Application

Once the application starts, you'll see an enhanced menu with the following options:

1. **Add Task**: Create a new task by entering a title, optional description, due date, priority, and tags
2. **List Tasks**: View all tasks with their ID, title, status (●/○), due date, priority, and tags
3. **Update Task**: Modify an existing task by specifying its ID
4. **Delete Task**: Remove a task by specifying its ID
5. **Toggle Task Status**: Mark a task as complete/incomplete by specifying its ID
6. **Search Tasks**: Find tasks by keyword in title, description, or tags
7. **Filter Tasks**: Show tasks by status, priority, or due date range
8. **Sort Tasks**: Order tasks by due date, priority, title, or creation order
9. **Exit**: Quit the application

### Example Usage Session

```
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
ID  | Title                | Status | Due Date   | Priority | Tags
----|----------------------|--------|------------|----------|------------------
1   | Prepare project      | ○      | 2026-01-15 | High     | work, urgent, prop
    | proposal             |        |            |          | osal

Enter your choice: 9
Goodbye!
```

## Development

To run the application during development:

```bash
cd src
python main.py
```

## Architecture

The application follows a modular design with extensions for Intermediate features:

- `models.py`: Extended Task dataclass with due_date, priority, and tags attributes
- `repository.py`: Enhanced with search, filter, and sort operations
- `cli.py`: Extended with new commands for search, filter, sort, and improved display
- `main.py`: Updated entry point with enhanced menu system