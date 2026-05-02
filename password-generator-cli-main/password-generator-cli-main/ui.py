from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def display_header():
    console.print("[bold cyan]🛡️ SECURE-PASS CLI v1.0[/bold cyan]", justify="center")
    console.print("—" * 30, justify="center")

def show_result(pwd, entropy):
    # Color coding based on strength
    color = "green" if entropy > 60 else "yellow" if entropy > 40 else "red"
    
    console.print(Panel(f"[bold white]{pwd}[/bold white]", title="Your New Password", border_style=color))
    console.print(f"[bold]Strength Score:[/bold] {entropy} bits")
    console.print(f"[bold]Security Level:[/bold] [{color}]{'●' * (int(entropy/15)+1)}[/]\n")