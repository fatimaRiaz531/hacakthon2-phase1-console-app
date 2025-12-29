# Todo CLI Application

A command-line interface application for managing todo tasks, built with Python.

## Overview

This application allows users to manage their todo tasks through a simple command-line interface. It follows spec-driven development principles and uses in-memory storage for task management.

## Features

- Add new tasks
- Delete existing tasks
- Update task descriptions
- View all tasks with their completion status
- Mark tasks as complete/incomplete
- Interactive command-line interface

## Installation

This application requires Python 3.13 or higher.

1. Clone or download this repository
2. Navigate to the project directory

## Usage

To run the application:

```bash
cd todo-cli
python -m src.todo.main
```

**Important**: Use `python -m` to run as a module, not `python src/todo/main.py` directly, to ensure proper import resolution.

## Available Commands

- `add "title" "description"` - Add a new task with title and optional description
- `delete <id>` - Delete task with the specified ID
- `update <id> "new title" "new description"` - Update the title and description of the task
- `list` - Show all tasks with their status
- `complete <id>` - Mark task as complete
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

## License

This project follows the principles outlined in Constitution.md for open development.