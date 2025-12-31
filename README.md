# Phase I – Todo In-Memory Console App

This project is Phase I of the "Evolution of Todo" hackathon.

## Tech Stack
- Python 3.13+
- Spec-Kit Plus
- Claude Code

## Features
- Add Task
- View Tasks
- Update Task
- Delete Task
- Mark Task Complete

## Setup
```bash
python src/main.py
```

## Usage

To run the application:

```bash
python -m src.todo.main
```

**Important**: Use `python -m` to run as a module, not `python src/todo/main.py` directly, to ensure proper import resolution.

## Available Commands

- `add "title" "description"` - Add a new task with title and optional description
- `delete <id>` - Delete task with the specified ID
- `update <id> "new title" "new description"` - Update the title and description of the task
- `list` - Show all tasks with their status
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete (NEW!)
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Example Usage

```
> add Buy groceries
Added task: [1] [ ] Buy groceries

> add Finish project report
Added task: [2] [ ] Finish project report

> list
Task List:
[1] [ ] Buy groceries
[2] [ ] Finish project report

> complete 1
Marked task as complete: [1] [X] Buy groceries

> list
Task List:
[1] [X] Buy groceries
[2] [ ] Finish project report

> incomplete 1
Marked task as incomplete: [1] [ ] Buy groceries

> quit
Goodbye!
```

## Architecture

The application follows a clear separation of concerns:

- `models.py` - Contains the Task dataclass and related data structures
- `service.py` - Contains all business logic for todo operations
- `main.py` - Contains the CLI interface and command parsing

## Development

This project was developed using Claude Code following spec-driven development principles. All code was generated based on the specifications in the `specs/` directory.