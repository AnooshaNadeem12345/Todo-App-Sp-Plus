# Quickstart Guide: Todo Console Application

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

To start the todo application:

```bash
uv run src/main.py
```

## Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Create a new task by entering a title and optional description
2. **List Tasks**: View all tasks with their ID, title, status (●/○), and description
3. **Update Task**: Modify an existing task by specifying its ID
4. **Delete Task**: Remove a task by specifying its ID
5. **Toggle Task Status**: Mark a task as complete/incomplete by specifying its ID
6. **Exit**: Quit the application

### Example Usage Session

```
Welcome to the Todo Console Application!
Options:
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice: 1
Enter task title: Buy groceries
Enter task description (optional): Get milk, bread, and eggs
Task added successfully with ID: 1

Enter your choice: 2
ID  | Title         | Status | Description
----|---------------|--------|------------------------
1   | Buy groceries | ○      | Get milk, bread, and eggs

Enter your choice: 5
Enter task ID to toggle: 1
Task status toggled successfully.

Enter your choice: 2
ID  | Title         | Status | Description
----|---------------|--------|------------------------
1   | Buy groceries | ●      | Get milk, bread, and eggs

Enter your choice: 6
Goodbye!
```

## Development

To run the application during development:

```bash
cd src
python main.py
```

## Architecture

The application follows a modular design:

- `models.py`: Contains the Task dataclass definition
- `repository.py`: Handles in-memory storage and task operations
- `cli.py`: Implements the console user interface and menu system
- `main.py`: Entry point that initializes the repository and starts the CLI loop