"""
TALKIE ADVANCED UI SYSTEM
Rich-based user interface with dashboards, tables, and visualizations
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.layout import Layout
from rich.text import Text
import os
import json
from datetime import datetime

console = Console()

class TalkieUI:
    """Advanced UI system for Talkie"""
    
    def __init__(self):
        self.session_start = datetime.now()
        self.stats = {
            'gestures_collected': 0,
            'models_trained': 0,
            'predictions_made': 0,
            'accuracy_scores': []
        }
    
    def show_banner(self):
        """Display attractive project banner"""
        banner = """
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║   [bold cyan]🎙️  TALKIE - ADVANCED SIGN LANGUAGE AI  🎙️[/bold cyan]           ║
║                                                                    ║
║  [bold yellow]Real-time Gesture Recognition & Text-to-Speech[/bold yellow]         ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
        """
        console.print(Panel(banner, expand=False, border_style="cyan"))
    
    def show_main_menu(self):
        """Show advanced main menu"""
        menu_items = [
            ("[bold cyan]1[/bold cyan]", "📊 [bold]Data Management[/bold]", "Collect, view, and manage gesture data"),
            ("[bold cyan]2[/bold cyan]", "🧠 [bold]Model Training[/bold]", "Train with advanced options & optimization"),
            ("[bold cyan]3[/bold cyan]", "🎮 [bold]Real-time Recognition[/bold]", "Live gesture detection & speech output"),
            ("[bold cyan]4[/bold cyan]", "📈 [bold]Analytics Dashboard[/bold]", "View statistics and performance metrics"),
            ("[bold cyan]5[/bold cyan]", "⚙️  [bold]Settings & Config[/bold]", "Customize system parameters"),
            ("[bold cyan]6[/bold cyan]", "🚀 [bold]Advanced Features[/bold]", "Gesture sequences, multi-hand, etc."),
            ("[bold cyan]7[/bold cyan]", "ℹ️  [bold]Help & Guides[/bold]", "Documentation and tutorials"),
            ("[bold cyan]8[/bold cyan]", "❌ [bold]Exit[/bold]", "Close Talkie application"),
        ]
        
        table = Table(title="[bold cyan]MAIN MENU[/bold cyan]", show_header=False)
        table.add_column("ID", style="cyan", width=6)
        table.add_column("Option", style="magenta", width=25)
        table.add_column("Description", style="white")
        
        for id_col, option, desc in menu_items:
            table.add_row(id_col, option, desc)
        
        console.print(table)
    
    def show_data_menu(self):
        """Show data management submenu"""
        table = Table(title="[bold cyan]DATA MANAGEMENT[/bold cyan]")
        table.add_column("Option", style="cyan", width=10)
        table.add_column("Action", style="magenta")
        table.add_column("Description", style="white")
        
        options = [
            ("1", "📷 Collect Data", "Capture new hand gesture samples"),
            ("2", "📂 View Data", "Browse collected datasets"),
            ("3", "🔄 Augment Data", "Generate synthetic variations"),
            ("4", "📊 Data Stats", "View collection statistics"),
            ("5", "🗑️  Clear Data", "Delete old data"),
            ("6", "⬅️  Back", "Return to main menu"),
        ]
        
        for opt, action, desc in options:
            table.add_row(opt, action, desc)
        
        console.print(table)
    
    def show_training_menu(self):
        """Show model training submenu"""
        table = Table(title="[bold cyan]MODEL TRAINING[/bold cyan]")
        table.add_column("Option", style="cyan", width=10)
        table.add_column("Mode", style="magenta")
        table.add_column("Details", style="white")
        
        options = [
            ("1", "🚀 Quick Train", "Fast training with default settings"),
            ("2", "⚙️  Advanced", "Full hyperparameter customization"),
            ("3", "🔄 Cross-Validate", "10-fold cross-validation"),
            ("4", "🆚 Compare Models", "Test multiple algorithms"),
            ("5", "📊 Model Info", "View current model stats"),
            ("6", "💾 Export Model", "Save model to file"),
            ("7", "⬅️  Back", "Return to main menu"),
        ]
        
        for opt, mode, details in options:
            table.add_row(opt, mode, details)
        
        console.print(table)
    
    def show_recognition_menu(self):
        """Show recognition submenu"""
        table = Table(title="[bold cyan]RECOGNITION MODES[/bold cyan]")
        table.add_column("Option", style="cyan", width=10)
        table.add_column("Mode", style="magenta")
        table.add_column("Features", style="white")
        
        options = [
            ("1", "👆 Single Gesture", "Recognize individual hand gestures"),
            ("2", "🤝 Dual Hand", "Multi-hand recognition"),
            ("3", "🔗 Sequences", "Recognize gesture combinations"),
            ("4", "🎬 Record Mode", "Save recognized gestures to file"),
            ("5", "📊 Real-time Stats", "Live performance monitoring"),
            ("6", "⬅️  Back", "Return to main menu"),
        ]
        
        for opt, mode, features in options:
            table.add_row(opt, mode, features)
        
        console.print(table)
    
    def show_progress(self, title, total=100):
        """Show progress bar with title"""
        return Progress(
            TextColumn(f"[bold cyan]{title}[/bold cyan]"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:.0f}%"),
            console=console
        )
    
    def show_stats_dashboard(self, data_points=None):
        """Show statistics dashboard"""
        # Create layout
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="body"),
            Layout(name="footer", size=3)
        )
        
        # Header
        layout["header"].update(
            Panel(
                "[bold cyan]📊 ANALYTICS DASHBOARD[/bold cyan]",
                style="cyan"
            )
        )
        
        # Body - create stats
        layout["body"].split_row(
            Layout(name="left"),
            Layout(name="center"),
            Layout(name="right")
        )
        
        # Sample stats
        stats_left = Table(title="[bold]Data Collection[/bold]", show_header=False)
        stats_left.add_row("Total Samples:", "[bold cyan]1500[/bold cyan]")
        stats_left.add_row("Gesture Classes:", "[bold green]5[/bold green]")
        stats_left.add_row("Data Size:", "[bold yellow]1.7 MB[/bold yellow]")
        
        stats_center = Table(title="[bold]Model Performance[/bold]", show_header=False)
        stats_center.add_row("Accuracy:", "[bold green]100%[/bold green]")
        stats_center.add_row("Precision:", "[bold green]100%[/bold green]")
        stats_center.add_row("Recall:", "[bold green]100%[/bold green]")
        
        stats_right = Table(title="[bold]Runtime[/bold]", show_header=False)
        stats_right.add_row("FPS:", "[bold cyan]30[/bold cyan]")
        stats_right.add_row("Latency:", "[bold cyan]50ms[/bold cyan]")
        stats_right.add_row("Memory:", "[bold yellow]256MB[/bold yellow]")
        
        layout["left"].update(Panel(stats_left))
        layout["center"].update(Panel(stats_center))
        layout["right"].update(Panel(stats_right))
        
        # Footer
        layout["footer"].update(
            Panel(
                "[cyan]Last Updated:[/cyan] " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                style="dim"
            )
        )
        
        console.print(layout)
    
    def show_table(self, title, columns, rows):
        """Generic table display"""
        table = Table(title=f"[bold cyan]{title}[/bold cyan]")
        for col in columns:
            table.add_column(col, style="cyan")
        for row in rows:
            table.add_row(*row)
        console.print(table)
    
    def show_error(self, message):
        """Display error message"""
        console.print(
            Panel(
                f"[bold red]❌ ERROR[/bold red]\n{message}",
                style="red",
                expand=False
            )
        )
    
    def show_success(self, message):
        """Display success message"""
        console.print(
            Panel(
                f"[bold green]✅ SUCCESS[/bold green]\n{message}",
                style="green",
                expand=False
            )
        )
    
    def show_info(self, title, message):
        """Display info message"""
        console.print(
            Panel(
                message,
                title=f"[bold cyan]{title}[/bold cyan]",
                style="blue",
                expand=False
            )
        )
    
    def show_settings_panel(self):
        """Show settings configuration panel"""
        table = Table(title="[bold cyan]SYSTEM SETTINGS[/bold cyan]")
        table.add_column("Setting", style="cyan")
        table.add_column("Current Value", style="magenta")
        table.add_column("Options", style="white")
        
        settings = [
            ("Buffer Size", "10 frames", "5-20 frames"),
            ("TTS Speed", "150 wpm", "50-300 wpm"),
            ("Confidence Threshold", "0.7", "0.0-1.0"),
            ("Detection FPS", "30", "15-60"),
            ("Model Type", "RandomForest", "RF, SVM, Neural Net"),
        ]
        
        for setting, value, options in settings:
            table.add_row(setting, f"[bold yellow]{value}[/bold yellow]", options)
        
        console.print(table)
    
    def show_advanced_features(self):
        """Show advanced features menu"""
        table = Table(title="[bold cyan]ADVANCED FEATURES[/bold cyan]")
        table.add_column("Feature", style="cyan")
        table.add_column("Status", style="magenta")
        table.add_column("Description", style="white")
        
        features = [
            ("🔗 Gesture Sequences", "[yellow]🔄 Beta[/yellow]", "Combine gestures into sequences"),
            ("🤝 Multi-Hand Support", "[red]❌ Disabled[/red]", "Recognize two hands simultaneously"),
            ("🎯 Gesture Refinement", "[green]✅ Ready[/green]", "Fine-tune recognition for you"),
            ("📹 Video Export", "[green]✅ Ready[/green]", "Save annotated video with detections"),
            ("☁️  Cloud Sync", "[red]❌ Disabled[/red]", "Sync models and data to cloud"),
            ("🧠 Neural Network", "[yellow]🔄 Beta[/yellow]", "Deep learning based model"),
        ]
        
        for feature, status, desc in features:
            table.add_row(feature, status, desc)
        
        console.print(table)

# Global UI instance
ui = TalkieUI()

if __name__ == "__main__":
    ui.show_banner()
    ui.show_main_menu()
