# Claude Code Instructions for Todo CLI

## Project Context
This is a Todo CLI application built following spec-driven development principles. All code must adhere to the Constitution.md guidelines.

## How to Work with This Project
- Always refer to Constitution.md for architectural principles
- Check phase1-todo.spec.md for specific implementation requirements
- Models are in src/todo/models.py
- Business logic is in src/todo/service.py
- CLI interface is in src/todo/main.py

## Development Workflow
1. Read the specification in specs/phase1-todo.spec.md
2. Implement functionality following the architecture rules
3. Maintain in-memory storage as specified
4. Follow separation of concerns (models, service, main)

## Common Commands
- To run: `python -m src.todo.main`
- All functionality should be accessible via CLI commands

## File Descriptions
- `src/todo/models.py` - Contains Task dataclass and related structures
- `src/todo/service.py` - Contains all business logic for todo operations
- `src/todo/main.py` - Contains CLI interface and command parsing
- `specs/phase1-todo.spec.md` - Detailed specification for Phase I implementation