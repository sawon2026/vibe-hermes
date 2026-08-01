#!/usr/bin/env python3
"""VibeHermes — Self-improving agent for vibe coders."""

import sys
from pathlib import Path

# Ensure package is importable
sys.path.insert(0, str(Path(__file__).parent))

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from agent.core import VibeHermes

console = Console()


def main():
    console.print(Panel.fit(
        "[bold cyan]VibeHermes[/bold cyan]\n"
        "Self-improving agent for vibe coders\n"
        "Type your vibe or idea. Type [bold]exit[/bold] to quit.",
        border_style="cyan"
    ))

    agent = VibeHermes()

    while True:
        try:
            user_input = console.input("\n[bold green]You:[/bold green] ").strip()
            if not user_input:
                continue
            if user_input.lower() in {"exit", "quit", "q"}:
                console.print("[dim]Bye. Keep building.[/dim]")
                break

            console.print("\n[bold cyan]VibeHermes:[/bold cyan]")
            with console.status("[bold]Thinking & building...[/bold]", spinner="dots"):
                reply = agent.chat(user_input)

            console.print(Markdown(reply))

        except KeyboardInterrupt:
            console.print("\n[dim]Interrupted. Bye.[/dim]")
            break
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")


if __name__ == "__main__":
    main()
