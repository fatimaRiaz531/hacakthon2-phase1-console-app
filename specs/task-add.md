# Feature: Add Task

## User Story
As a user, I want to add a new task so that I can keep track of things I need to do.

## Acceptance Criteria
- User is prompted for a task title.
- Title is required and validated.
- User may optionally add a description.
- A unique ID is assigned automatically.
- Task is stored in memory.
- Confirmation message is shown after creation.

## Error Handling
- Empty titles are rejected with a clear message.

## Command Format
- `add "title" "description"` - Add a new task with title and optional description
- Title must be 1-200 characters
- Description is optional, max 500 characters