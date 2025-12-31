# Feature: View Tasks

## User Story
As a user, I want to see all my tasks so I know what I need to do.

## Acceptance Criteria
- Display all tasks in a list.
- Each task shows:
  - ID
  - Title
  - Completion status
- Completed tasks are visually distinguishable.
- If no tasks exist, show a friendly message.

## Display Format
- List command should show: `[ID] [X| ] Title`
  - Where [X] indicates completed task
  - Where [ ] indicates incomplete task
- Example: `[1] [ ] Buy groceries`
- Example: `[2] [X] Finish report`