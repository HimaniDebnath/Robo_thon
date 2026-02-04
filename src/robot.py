from rich.console import Console
from rich.syntax import Syntax
from rich.prompt import Confirm
from .llm_client import LLMClient
import sys

class Robot:
    def __init__(self):
        self.console = Console()
        try:
            self.llm = LLMClient()
        except ValueError as e:
            self.console.print(f"[bold red]Error initializing LLM Client:[/bold red] {e}")
            self.console.print("Please set the OPENROUTER_API_KEY environment variable.")
            sys.exit(1)

    def execute_task(self, task_description: str):
        self.console.print(f"[bold blue]Processing task:[/bold blue] {task_description}...")
        
        try:
            with self.console.status("Thinking...", spinner="dots"):
                generated_code = self.llm.generate_code(task_description)
        except ValueError as e:
            self.console.print(f"[bold red]Configuration Error:[/bold red] {e}")
            self.console.print("Please ensure you have a .env file with OPENROUTER_API_KEY set.")
            return

        if generated_code.startswith("Error"):
            self.console.print(f"[bold red]Failed to generate code:[/bold red] {generated_code}")
            return

        self.console.print("\n[bold green]Generated Python Code:[/bold green]")
        syntax = Syntax(generated_code, "python", theme="monokai", line_numbers=True)
        self.console.print(syntax)
        self.console.print("")

        if Confirm.ask("[bold yellow]Do you want to execute this code?[/bold yellow]"):
            self.console.print("[bold green]Executing...[/bold green]")
            try:
                # Create a safe globals dictionary with standard modules potentially needed
                # We let the code import what it needs, but we can pre-import standard ones if we want
                # Actually, exec runs in the current context unless specified. 
                # Better to provide a clean dict but allow imports.
                exec_globals = {}
                exec(generated_code, exec_globals)
                self.console.print("[bold green]Task completed successfully![/bold green]")
            except Exception as e:
                self.console.print(f"[bold red]Error during execution:[/bold red] {e}")
        else:
            self.console.print("[bold red]Execution cancelled.[/bold red]")
