import sys
from src.robot import Robot
from rich.console import Console

def main():
    console = Console()
    robot = Robot()

    if len(sys.argv) > 1:
        # Single command mode
        task = " ".join(sys.argv[1:])
        robot.execute_task(task)
    else:
        # Interactive mode
        console.print("[bold blue]AI Robot CLI[/bold blue]")
        console.print("Type your command natural language (or 'exit' to quit).")
        
        while True:
            try:
                task = console.input("\n[bold purple]Command > [/bold purple]")
                if task.lower() in ("exit", "quit"):
                    break
                if not task.strip():
                    continue
                
                robot.execute_task(task)
            except KeyboardInterrupt:
                console.print("\nExiting...")
                break

if __name__ == "__main__":
    main()
