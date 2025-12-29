from typing import List, Optional
from datetime import datetime
from .models import Task, TasksList


class TodoService:
    """
    Service class that handles all business logic for todo operations.
    Uses in-memory storage as per the requirements.
    """

    def __init__(self):
        self.tasks: TasksList = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The task title
            description: The task description (optional)

        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
            created_at=datetime.now()
        )
        self.tasks.append(task)
        self._next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task with the specified ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def update_task(self, task_id: int, new_title: str, new_description: Optional[str] = None) -> bool:
        """
        Update the title and description of a task with the specified ID.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task
            new_description: The new description for the task (optional)

        Returns:
            True if the task was found and updated, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                task.title = new_title
                task.description = new_description
                return True
        return False

    def get_all_tasks(self) -> TasksList:
        """
        Get all tasks.

        Returns:
            List of all Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            True if the task was found and marked complete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            True if the task was found and marked incomplete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            The next available ID
        """
        return self._next_id