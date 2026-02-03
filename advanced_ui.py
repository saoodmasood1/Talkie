"""
TALKIE ADVANCED UI - Rich-based Beautiful Interface
"""
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.layout import Layout
from rich.text import Text
from rich.columns import Columns
from rich.align import Align
from rich.box import ROUNDED
import time
from datetime import datetime

console = Console()

class AdvancedUI:
    """Advanced UI components using Rich library"""
    console = console  # Make console accessible as class attribute
    
    @staticmethod
    def show_header(title, subtitle=""):
        """Display beautiful header"""
        console.clear()
        header = f"🎙️  {title}"
        console.print(Panel(header, subtitle=subtitle, expand=True, box=ROUNDED, 
                           style="bold cyan", padding=(1, 2)))
    
    @staticmethod
    def show_stats(stats_dict):
        """Display statistics in a fancy table"""
        table = Table(title="📊 System Statistics", box=ROUNDED, show_header=True)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        for key, value in stats_dict.items():
            table.add_row(key, str(value))
        
        console.print(table)
    
    @staticmethod
    def show_progress_bar(description, total, current):
        """Show progress bar"""
        progress = Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        )
        with progress:
            task_id = progress.add_task(description, total=total)
            for i in range(current, total + 1):
                progress.update(task_id, advance=1)
                time.sleep(0.01)
    
    @staticmethod
    def show_success(message):
        """Show success message"""
        console.print(f"[green]✓[/green] {message}")
    
    @staticmethod
    def show_error(message):
        """Show error message"""
        console.print(f"[red]✗[/red] {message}")
    
    @staticmethod
    def show_info(message):
        """Show info message"""
        console.print(f"[blue]ℹ[/blue] {message}")
    
    @staticmethod
    def show_warning(message):
        """Show warning message"""
        console.print(f"[yellow]⚠[/yellow] {message}")
    
    @staticmethod
    def show_menu(options, title="Menu"):
        """Display interactive menu"""
        table = Table(title=title, box=ROUNDED)
        table.add_column("Option", style="cyan")
        table.add_column("Description", style="green")
        
        for num, desc in options.items():
            table.add_row(str(num), desc)
        
        console.print(table)
    
    @staticmethod
    def show_gesture_preview(gesture_name, samples_count, accuracy):
        """Show gesture preview card"""
        card = Panel(
            f"[bold cyan]{gesture_name}[/bold cyan]\n"
            f"Samples: [yellow]{samples_count}[/yellow]\n"
            f"Accuracy: [green]{accuracy:.1f}%[/green]",
            expand=False, box=ROUNDED, style="bold"
        )
        console.print(card)
    
    @staticmethod
    def show_comparison_table(models):
        """Show model comparison"""
        table = Table(title="🧠 Model Comparison", box=ROUNDED)
        table.add_column("Model", style="cyan")
        table.add_column("Accuracy", style="green")
        table.add_column("Gestures", style="yellow")
        table.add_column("Timestamp", style="magenta")
        
        for model in models:
            table.add_row(
                model.get('name', 'Unknown'),
                f"{model.get('accuracy', 0):.1f}%",
                str(model.get('gestures', 0)),
                model.get('timestamp', 'N/A')
            )
        
        console.print(table)
    
    @staticmethod
    def create_dashboard(title, sections):
        """Create multi-section dashboard"""
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="body"),
            Layout(name="footer", size=3)
        )
        
        layout["header"].update(Panel(title, style="bold cyan"))
        layout["footer"].update(Panel("Press Ctrl+C to exit", style="dim"))
        
        console.print(layout)

class Colors:
    """Color definitions for consistent styling"""
    SUCCESS = "green"
    ERROR = "red"
    WARNING = "yellow"
    INFO = "blue"
    PRIMARY = "cyan"
    SECONDARY = "magenta"
    ACCENT = "yellow"

class Icons:
    """Icon definitions"""
    SUCCESS = "✓"
    ERROR = "✗"
    WARNING = "⚠"
    INFO = "ℹ"
    CAMERA = "📷"
    BRAIN = "🧠"
    SOUND = "🎙️"
    CHART = "📊"
    SETTINGS = "⚙️"
    FOLDER = "📂"
    FILE = "📄"
    ARROW = "→"
    LOADING = "⏳"
