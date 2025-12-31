import sys
from typing import List
from .service import TodoService


class TodoCLI:
    """
    Command-line interface for the Todo application.
    Handles user input and commands according to the specification.
    """

    def __init__(self):
        self.service = TodoService()

    def show_help(self):
        """Display help information with available commands."""
        help_text = """
Available commands:
  add "title" "description"  - Add a new task with title and optional description
  delete <id>              - Delete task with the specified ID
  update <id> "new title" "new description" - Update the title and description of the task
  list                     - Show all tasks with their status
  complete <id>            - Mark task as complete
  incomplete <id>          - Mark task as incomplete
  help                     - Show this help message
  quit/exit                - Exit the application
        """
        print(help_text)

    def parse_command(self, user_input: str) -> List[str]:
        """
        Parse the user input into command and arguments, preserving quoted strings.

        Args:
            user_input: Raw user input string

        Returns:
            List of command parts
        """
        parts = []
        current_part = ""
        in_quotes = False
        i = 0

        while i < len(user_input):
            char = user_input[i]

            if char == '"' and (i == 0 or user_input[i-1] != '\\'):
                in_quotes = not in_quotes
            elif char == ' ' and not in_quotes:
                if current_part:
                    parts.append(current_part)
                    current_part = ""
            else:
                current_part += char
            i += 1

        if current_part:
            parts.append(current_part)

        return parts

    def handle_add(self, args: List[str]):
        """Handle the 'add' command according to specification."""
        if len(args) < 2:  # At least command and title
            print('Usage: add "title" "description" (description is optional)')
            return

        title = args[1]
        description = args[2] if len(args) > 2 else None

        task = self.service.add_task(title, description)
        print(f"Added task: {task}")

    def handle_delete(self, args: List[str]):
        """Handle the 'delete' command according to specification."""
        if len(args) != 2:
            print("Usage: delete <id>")
            return

        try:
            task_id = int(args[1])
            if self.service.delete_task(task_id):
                print(f"Deleted task with ID {task_id}")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please provide a number.")

    def handle_update(self, args: List[str]):
        """Handle the 'update' command according to specification."""
        if len(args) < 3:  # At least command, id, and new title
            print('Usage: update <id> "new title" "new description" (description is optional)')
            return

        try:
            task_id = int(args[1])
            new_title = args[2]
            new_description = args[3] if len(args) > 3 else None

            if self.service.update_task(task_id, new_title, new_description):
                task = self.service.get_task_by_id(task_id)
                print(f"Updated task: {task}")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please provide a number.")

    def handle_list(self, args: List[str]):
        """Handle the 'list' command according to specification."""
        if len(args) != 1:
            print("Usage: list")
            return

        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
        else:
            print("Task List:")
            for task in tasks:
                print(task)

    def handle_complete(self, args: List[str]):
        """Handle the 'complete' command according to specification."""
        if len(args) != 2:
            print("Usage: complete <id>")
            return

        try:
            task_id = int(args[1])
            if self.service.mark_task_complete(task_id):
                task = self.service.get_task_by_id(task_id)
                print(f"Marked task as complete: {task}")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please provide a number.")

    def handle_incomplete(self, args: List[str]):
        """Handle the 'incomplete' command according to specification."""
        if len(args) != 2:
            print("Usage: incomplete <id>")
            return

        try:
            task_id = int(args[1])
            if self.service.mark_task_incomplete(task_id):
                task = self.service.get_task_by_id(task_id)
                print(f"Marked task as incomplete: {task}")
            else:
                print("Task not found.")
        except ValueError:
            print("Invalid task ID. Please provide a number.")

    def handle_quit(self, args: List[str]):
        """Handle the 'quit' command."""
        print("Goodbye!")
        sys.exit(0)

    def run(self):
        """Main loop for the CLI application."""
        print("Welcome to Todo CLI!")
        print("Type 'help' for available commands or 'quit' to exit.")

        while True:
            try:
                user_input = input("\n> ").strip()

                if not user_input:
                    continue

                parts = self.parse_command(user_input)
                command = parts[0].lower()

                if command == "help":
                    self.show_help()
                elif command == "add":
                    self.handle_add(parts)
                elif command == "delete":
                    self.handle_delete(parts)
                elif command == "update":
                    self.handle_update(parts)
                elif command == "list":
                    self.handle_list(parts)
                elif command == "complete":
                    self.handle_complete(parts)
                elif command == "incomplete":
                    self.handle_incomplete(parts)
                elif command in ["quit", "exit"]:
                    self.handle_quit(parts)
                else:
                    print("Unknown command. Type 'help' for available commands.")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                sys.exit(0)
            except EOFError:
                print("\nGoodbye!")
                sys.exit(0)


def main():
    """Entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()