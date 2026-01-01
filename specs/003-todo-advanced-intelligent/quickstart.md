# Quickstart Guide: Todo App – Advanced Level (Intelligent Features)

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

1. **Add Task**: Create a new task by entering a title, optional description, due date/time, priority, and tags
2. **Add Recurring Task**: Create a recurring task with specified frequency (daily/weekly/monthly)
3. **List Tasks**: View all tasks with their ID, title, status (●/○), due date/time, priority, tags, and recurrence indicators
4. **Update Task**: Modify an existing task by specifying its ID
5. **Delete Task**: Remove a task by specifying its ID
6. **Toggle Task Status**: Mark a task as complete/incomplete by specifying its ID
7. **Search Tasks**: Find tasks by keyword in title, description, or tags
8. **Filter Tasks**: Show tasks by status, priority, or due date range
9. **Sort Tasks**: Order tasks by due date, priority, title, or creation order
10. **Exit**: Quit the application

### Example Usage Session

```
Welcome to the Advanced Todo Console Application!
Options:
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

Enter your choice: 2
Enter task title: Daily Standup
Enter task description (optional): Team daily meeting
Enter due date and time (YYYY-MM-DD HH:MM, optional): 2026-01-02 09:00
Enter priority (High/Medium/Low, default: Medium): Medium
Enter tags (comma-separated, optional): work, meeting
Enter recurrence pattern (daily/weekly/monthly): daily
Task added successfully with ID: 1

Enter your choice: 3
ID  | Title        | Status | Due Date     | Priority | Tags      | Recur
----|--------------|--------|--------------|----------|-----------|-------
1   | Daily Standup| ○      | 2026-01-02 09:00 | Medium | work, meet| ⮌
     |              |        |              |          | ing       |

Enter your choice: 10
Goodbye!
```

## Development

To run the application during development:

```bash
cd src
python main.py
```

## Architecture

The application follows a modular design with extensions for Advanced features:

- `models.py`: Extended Task dataclass with due_datetime, recurrence_pattern, and last_generated attributes
- `repository.py`: Enhanced with recurrence engine and overdue checks
- `notifications.py`: New module for browser/system notifications
- `cli.py`: Extended with new commands for recurring tasks and improved display
- `main.py`: Updated entry point with recurrence checks and notification triggers