# Phase 1: Todo CLI Specification

## Overview
Implement a command-line interface for managing todo tasks with the following functionality:
- Add new tasks
- Delete tasks
- Update task details
- View all tasks
- Mark tasks as complete/incomplete

## Requirements

### Core Data Structure
- Task entity with: id (int), description (str), completed (bool), created_at (datetime)
- Use in-memory storage only (no persistent storage)
- Use Python dataclass for Task model

### Commands
1. `add <description>` - Add a new task with the given description
2. `delete <id>` - Delete task with the specified ID
3. `update <id> <new_description>` - Update the description of the task with the specified ID
4. `list` - Show all tasks with their status (completed/incomplete)
5. `complete <id>` - Mark task as complete
6. `incomplete <id>` - Mark task as incomplete
7. `help` - Show available commands
8. `quit` or `exit` - Exit the application

### Error Handling
- Invalid command should show "Unknown command. Type 'help' for available commands."
- Invalid task ID should show "Task not found."
- Missing arguments should show appropriate error messages

### Display Format
- List command should show: `[ID] [X| ] Description`
  - Where [X] indicates completed task
  - Where [ ] indicates incomplete task
- Example: `[1] [ ] Buy groceries`
- Example: `[2] [X] Finish report`

### Storage
- Use in-memory list to store tasks
- Tasks should persist during the session
- No data should be saved after program exits

## Implementation Notes
- Use Python's cmd module or argparse for CLI parsing
- Use datetime module for timestamps
- Follow Python PEP 8 style guidelines
- Include type hints
- Add docstrings for all functions