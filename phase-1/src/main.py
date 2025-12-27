"""Interactive CLI for Todo management."""

import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from .repository import TaskRepository, ValidationError, TaskNotFoundError, InvalidInputError


console = Console()


class TodoCLI:
    """Interactive CLI for todo management."""

    def __init__(self) -> None:
        """Initialize the CLI with a task repository."""
        self.repo = TaskRepository()
        self.running = True

    def run(self) -> None:
        """Main application loop."""
        self.display_banner()

        while self.running:
            try:
                command = self.get_command()
                self.execute_command(command)
            except KeyboardInterrupt:
                self.handle_interrupt()
                break
            except Exception as e:
                self.handle_unexpected_error(e)

    def display_banner(self) -> None:
        """Show application header."""
        banner = Panel.fit(
            "[bold cyan]═══════════════════════════════════════[/bold cyan]\n"
            "[bold yellow]     📝 Todo CLI Application v2.0     [/bold yellow]\n"
            "[bold cyan]═══════════════════════════════════════[/bold cyan]\n\n"
            "[green]✨ Manage your tasks with ease! ✨[/green]\n"
            f"[dim]💾 Storage: {self.repo._storage_path}[/dim]",
            border_style="bold cyan",
            padding=(1, 2),
        )
        console.print("\n")
        console.print(banner)
        console.print("\n")

        # Command list in a box
        commands_box = Panel(
            "[bold]Available Commands:[/bold]\n\n"
            "[cyan]add[/cyan]     [cyan]list[/cyan]     [cyan]update[/cyan]     [cyan]delete[/cyan]     "
            "[cyan]done[/cyan]     [cyan]clear[/cyan]     [cyan]help[/cyan]     [cyan]exit[/cyan]",
            border_style="cyan",
            padding=(0, 1),
        )
        console.print(commands_box)
        console.print()

    def get_command(self) -> str:
        """Prompt for and return user command."""
        return console.input("[bold]Enter command:[/bold] ").strip()

    def execute_command(self, command: str) -> None:
        """Route command to appropriate handler."""
        command_lower = command.lower()

        handlers = {
            "add": self.cmd_add,
            "list": self.cmd_list,
            "update": self.cmd_update,
            "delete": self.cmd_delete,
            "done": self.cmd_done,
            "clear": self.cmd_clear,
            "help": self.cmd_help,
            "exit": self.cmd_exit,
        }

        handler = handlers.get(command_lower)
        if handler:
            handler()
        else:
            self.cmd_unknown(command)

    def cmd_add(self) -> None:
        """Handle add command."""
        try:
            console.print("[bold cyan]➕ Add New Task[/bold cyan]", style="bold")
            console.print("─" * 50)
            title = console.input("[yellow]📝 Task title:[/yellow] ").strip()
            description = console.input(
                "[yellow]📄 Description (optional):[/yellow] "
            ).strip()

            task = self.repo.add(title, description)

            success_msg = Panel(
                f"[bold green]✓ Task #{task.id} created successfully![/bold green]\n\n"
                f"[cyan]Title:[/cyan] {task.title}\n"
                f"[cyan]Description:[/cyan] {task.description or '(none)'}\n"
                f"[dim]💾 Saved to: {self.repo._storage_path}[/dim]",
                border_style="green",
                padding=(0, 2),
            )
            console.print(success_msg)

        except ValidationError as e:
            console.print(Panel(
                f"[bold red]✗ Error:[/bold red] {e}\n\n"
                "Please try again with a valid title.",
                border_style="red",
                padding=(0, 2),
            ))

    def cmd_list(self) -> None:
        """Handle list command."""
        tasks = self.repo.get_all()

        if not tasks:
            empty_panel = Panel(
                "[bold yellow]📭 No tasks found[/bold yellow]\n\n"
                "Use the [cyan]'add'[/cyan] command to create your first task!\n"
                f"[dim]💾 Storage: {self.repo._storage_path}[/dim]",
                border_style="yellow",
                padding=(1, 2),
            )
            console.print(empty_panel)
            return

        # Create Rich table with better styling
        table = Table(
            title="[bold yellow]📋 Your Tasks[/bold yellow]",
            show_header=True,
            header_style="bold cyan",
            border_style="bold cyan",
            show_lines=True,
        )

        table.add_column("Status", style="bold", width=8)
        table.add_column("ID", justify="right", width=6)
        table.add_column("Title", width=30)
        table.add_column("Description", width=40)

        # Add rows with color coding
        completed_count = 0
        for task in tasks:
            status_style = task.status_color
            title_display = (
                task.title if len(task.title) <= 30 else task.title[:27] + "..."
            )
            desc_display = (
                task.description
                if len(task.description) <= 40
                else task.description[:37] + "..."
            )

            table.add_row(
                f"[{status_style}]{task.status_indicator}[/{status_style}]",
                f"[{status_style}]{task.id}[/{status_style}]",
                f"[{status_style}]{title_display}[/{status_style}]",
                f"[{status_style}]{desc_display}[/{status_style}]",
            )

            if task.is_completed:
                completed_count += 1

        console.print(table)
        console.print(
            f"\nTotal: {len(tasks)} tasks ({completed_count} completed, "
            f"{len(tasks) - completed_count} incomplete)\n"
        )

    def cmd_update(self) -> None:
        """Handle update command."""
        try:
            id_input = console.input("Enter task ID: ").strip()
            task_id = self.validate_id_input(id_input)

            # Get current task to show current values
            task = self.repo.get_by_id(task_id)

            console.print(f"\nCurrent title: [cyan]{task.title}[/cyan]")
            new_title_input = console.input(
                "Enter new title (press Enter to keep current): "
            ).strip()
            new_title = new_title_input if new_title_input else None

            console.print(f"Current description: [cyan]{task.description}[/cyan]")
            new_desc_input = console.input(
                "Enter new description (press Enter to keep current): "
            ).strip()
            new_description = new_desc_input if new_desc_input else None

            if new_title is None and new_description is None:
                console.print("[yellow]No changes made.[/yellow]\n")
                return

            updated_task = self.repo.update(task_id, new_title, new_description)
            console.print(f"[green]✓ Task #{task_id} updated successfully[/green]\n")
            console.print("Updated task:")
            console.print(
                f"  {updated_task.status_indicator} #{updated_task.id}: "
                f"{updated_task.title} - {updated_task.description}\n"
            )

        except InvalidInputError as e:
            console.print(f"[red]✗ Error: {e}[/red]\n")
        except TaskNotFoundError as e:
            console.print(f"[red]✗ Error: {e.message}[/red]\n")
        except ValidationError as e:
            console.print(f"[red]✗ Error: {e}[/red]\n")

    def cmd_delete(self) -> None:
        """Handle delete command."""
        try:
            id_input = console.input("Enter task ID: ").strip()
            task_id = self.validate_id_input(id_input)

            # Get task to show details for confirmation
            task = self.repo.get_by_id(task_id)

            console.print(f'\nTask to delete: [yellow]#{task.id}: "{task.title}"[/yellow]')
            confirmation = console.input(
                "Confirm deletion? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                self.repo.delete(task_id)
                console.print(f"[green]✓ Task #{task_id} deleted successfully[/green]\n")
            else:
                console.print("[yellow]Deletion cancelled.[/yellow]\n")

        except InvalidInputError as e:
            console.print(f"[red]✗ Error: {e}[/red]\n")
        except TaskNotFoundError as e:
            console.print(f"[red]✗ Error: {e.message}[/red]\n")

    def cmd_done(self) -> None:
        """Handle done/toggle command."""
        try:
            id_input = console.input("Enter task ID: ").strip()
            task_id = self.validate_id_input(id_input)

            task = self.repo.toggle_completion(task_id)
            status_text = "completed" if task.is_completed else "incomplete"
            console.print(f"[green]✓ Task #{task_id} marked as {status_text}[/green]")
            console.print(f"  {task.status_indicator} #{task.id}: {task.title}\n")

        except InvalidInputError as e:
            console.print(f"[red]✗ Error: {e}[/red]\n")
        except TaskNotFoundError as e:
            console.print(f"[red]✗ Error: {e.message}[/red]\n")

    def cmd_clear(self) -> None:
        """Handle clear all tasks command."""
        tasks = self.repo.get_all()

        if not tasks:
            console.print(Panel(
                "[yellow]No tasks to clear.[/yellow]",
                border_style="yellow",
                padding=(0, 2),
            ))
            return

        # Show warning
        warning_panel = Panel(
            f"[bold red]⚠️  WARNING[/bold red]\n\n"
            f"This will permanently delete ALL {len(tasks)} tasks!\n"
            "This action cannot be undone.",
            border_style="red",
            padding=(1, 2),
        )
        console.print(warning_panel)

        confirmation = console.input(
            "\n[bold]Type 'DELETE ALL' to confirm:[/bold] "
        ).strip()

        if confirmation == "DELETE ALL":
            self.repo.clear_all()
            console.print(Panel(
                f"[bold green]✓ All tasks cleared successfully![/bold green]\n\n"
                f"Deleted {len(tasks)} tasks.\n"
                f"[dim]💾 Storage file updated: {self.repo._storage_path}[/dim]",
                border_style="green",
                padding=(0, 2),
            ))
        else:
            console.print(Panel(
                "[yellow]Clear operation cancelled.[/yellow]\n\n"
                "Your tasks are safe!",
                border_style="yellow",
                padding=(0, 2),
            ))

    def cmd_help(self) -> None:
        """Handle help command."""
        help_panel = Panel(
            """[bold cyan]Todo CLI - Help[/bold cyan]

[bold]Available Commands:[/bold]

  [cyan]add[/cyan]       Create a new task
            Example: add → prompts for title and description

  [cyan]list[/cyan]      Display all tasks in a table
            Example: list → shows all tasks with status

  [cyan]update[/cyan]    Modify an existing task's title or description
            Example: update → prompts for task ID and new values

  [cyan]delete[/cyan]    Remove a task permanently
            Example: delete → prompts for task ID and confirmation

  [cyan]done[/cyan]      Toggle task completion status
            Example: done → prompts for task ID

  [cyan]help[/cyan]      Show this help message
            Example: help → displays this information

  [cyan]clear[/cyan]     Delete all tasks permanently
            Example: clear → prompts for confirmation

  [cyan]exit[/cyan]      Close the application
            Example: exit → quits (tasks are saved!)

[bold]Status Indicators:[/bold]
  [ ]  Incomplete task
  [X]  Completed task

[bold green]💾 Storage:[/bold green]
  Tasks are automatically saved to: """ + str(self.repo._storage_path) + """
  ✅ Your tasks persist across application restarts!
  ✅ Every operation is instantly saved!""",
            border_style="cyan",
        )
        console.print(help_panel)
        console.print()

    def cmd_exit(self) -> None:
        """Handle exit command."""
        goodbye_panel = Panel.fit(
            "[bold cyan]═══════════════════════════════════════[/bold cyan]\n"
            "[bold yellow]         👋 Goodbye!         [/bold yellow]\n"
            "[bold cyan]═══════════════════════════════════════[/bold cyan]\n\n"
            "[green]✅ All your tasks are saved![/green]\n"
            f"[dim]💾 Stored in: {self.repo._storage_path}[/dim]\n\n"
            "[cyan]Run the app again to continue where you left off.[/cyan]\n\n"
            "Have a productive day! 📝",
            border_style="bold green",
            padding=(1, 3),
        )
        console.print(goodbye_panel)
        self.running = False

    def cmd_unknown(self, command: str) -> None:
        """Handle unrecognized commands."""
        console.print(f"[red]✗ Unknown command: '{command}'[/red]")
        console.print("Type [cyan]'help'[/cyan] to see available commands.\n")

    def handle_interrupt(self) -> None:
        """Handle Ctrl+C gracefully."""
        console.print(
            "\n\n[yellow]Application interrupted by user[/yellow]"
        )
        console.print("Goodbye! Your tasks will be lost.\n")

    def handle_unexpected_error(self, error: Exception) -> None:
        """Handle unexpected exceptions."""
        console.print(
            "[red]✗ An unexpected error occurred. Please try again.[/red]"
        )
        console.print(
            f"[dim]Error details: {type(error).__name__}: {str(error)}[/dim]\n"
        )

    def validate_id_input(self, input_str: str) -> int:
        """
        Parse and validate task ID from user input.

        Args:
            input_str: User input string

        Returns:
            int: Valid task ID

        Raises:
            InvalidInputError: If input is not a valid positive integer
        """
        if not input_str.strip():
            raise InvalidInputError("ID cannot be empty")

        try:
            task_id = int(input_str)
            if task_id <= 0:
                raise InvalidInputError("ID must be a positive number")
            return task_id
        except ValueError:
            raise InvalidInputError(
                f"Invalid ID format: '{input_str}'. Please provide a numeric ID (e.g., 1, 2, 3)"
            )


def main() -> None:
    """Entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
