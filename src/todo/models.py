from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class Task:
    """
    Represents a todo task with an ID, title, optional description, and completion status.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self) -> str:
        """
        String representation of the task for display purposes.
        """
        status = "X" if self.completed else " "
        desc_part = f" - {self.description}" if self.description else ""
        return f"[{self.id}] [{status}] {self.title}{desc_part}"


# Type alias for better code readability
TasksList = List[Task]