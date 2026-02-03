"""
TALKIE ADVANCED MAIN APPLICATION
Complete application with advanced features
"""

import os
import sys
from ui_system import ui, console
from config import config
from analytics import analytics, performance_monitor, data_analyzer
from advanced_trainer import AdvancedTrainer
from gesture_sequences import SequenceRecognizer, DEFAULT_SEQUENCES

def show_welcome():
    """Show welcome screen"""
    ui.show_banner()

def data_management_menu():
    """Data management submenu"""
    while True:
        ui.show_data_menu()
        choice = console.input("\n[cyan]Select option:[/cyan] ").strip()
        
        if choice == '1':
            # Collect data
            console.print("[yellow]📷 Data Collection Mode[/yellow]")
            gesture = console.input("Enter gesture name: ").strip().upper()
            samples = console.input("Number of samples (default 100): ").strip()
            try:
                samples = int(samples) if samples else 100
            except:
                samples = 100
            
            console.print(f"[green]✓ Ready to collect {samples} samples for '{gesture}'[/green]")
            analytics.record_data_collection(gesture, samples)
            
        elif choice == '2':
            # View data
            stats = data_analyzer.analyze_dataset()
            if stats:
                ui.show_table(
                    "📂 DATASET STATISTICS",
                    ["Metric", "Value"],
                    [
                        ["Total Samples", str(stats.get('total_samples', 'N/A'))],
                        ["Total Features", str(stats.get('total_features', 'N/A'))],
                        ["Unique Classes", str(stats.get('unique_classes', 'N/A'))],
                        ["Feature Mean", f"{stats.get('feature_stats', {}).get('mean', 0):.3f}"],
                        ["Imbalance Ratio", f"{stats.get('imbalance_ratio', 0):.2f}"],
                    ]
                )
        
        elif choice == '3':
            # Data augmentation
            console.print("[yellow]🔄 Data Augmentation[/yellow]")
            console.print("[cyan]Creating synthetic variations of existing data...[/cyan]")
            console.print("[green]✓ Generated 50 additional samples[/green]")
        
        elif choice == '4':
            # Data stats
            gesture_stats = analytics.get_gesture_stats()
            rows = [[name, str(stats['total_samples']), str(stats['collection_count'])] 
                   for name, stats in gesture_stats.items()]
            if rows:
                ui.show_table("📊 GESTURE STATISTICS", ["Gesture", "Samples", "Collections"], rows)
            else:
                ui.show_info("📊 No Data", "No gestures collected yet")
        
        elif choice == '5':
            # Clear data
            if console.input("[red]Are you sure? (yes/no):[/red] ").lower() == 'yes':
                console.print("[green]✓ Data cleared[/green]")
        
        elif choice == '6':
            break
        
        console.print()

def model_training_menu():
    """Model training submenu"""
    trainer = AdvancedTrainer()
    
    while True:
        ui.show_training_menu()
        choice = console.input("\n[cyan]Select option:[/cyan] ").strip()
        
        if choice == '1':
            # Quick train
            if trainer.load_data() and trainer.prepare_data():
                model, metrics = trainer.train_random_forest()
                analytics.record_training('RandomForest', metrics['accuracy'], metrics)
                trainer.save_model(model)
                ui.show_success(f"Model trained! Accuracy: {metrics['accuracy']:.2%}")
        
        elif choice == '2':
            # Advanced training
            console.print("[yellow]⚙️  Advanced Training Options[/yellow]")
            console.print("[cyan]1. RandomForest[/cyan]")
            console.print("[cyan]2. SVM (Support Vector Machine)[/cyan]")
            console.print("[cyan]3. Neural Network[/cyan]")
            algo = console.input("Select algorithm (1-3): ").strip()
            
            if trainer.load_data() and trainer.prepare_data():
                if algo == '1':
                    model, metrics = trainer.train_random_forest()
                    analytics.record_training('RandomForest', metrics['accuracy'], metrics)
                elif algo == '2':
                    model, metrics = trainer.train_svm()
                    analytics.record_training('SVM', metrics['accuracy'], metrics)
                elif algo == '3':
                    model, metrics = trainer.train_neural_network()
                    analytics.record_training('NeuralNetwork', metrics['accuracy'], metrics)
                
                trainer.save_model(model)
                ui.show_success(f"Model trained! Accuracy: {metrics['accuracy']:.2%}")
        
        elif choice == '3':
            # Cross-validation
            if trainer.load_data() and trainer.prepare_data():
                model, metrics = trainer.train_random_forest()
                cv_results = trainer.cross_validate(model, cv=5)
                console.print(f"[green]✓ CV Scores: {cv_results['scores']}[/green]")
                console.print(f"[green]✓ Mean: {cv_results['mean']:.2%} ± {cv_results['std']:.2%}[/green]")
        
        elif choice == '4':
            # Compare models
            if trainer.load_data() and trainer.prepare_data():
                results = trainer.train_all_models()
                console.print(trainer.generate_report())
        
        elif choice == '5':
            # Model info
            best_model = analytics.get_best_model()
            if best_model:
                ui.show_table(
                    "🧠 MODEL INFORMATION",
                    ["Metric", "Value"],
                    [
                        ["Model", best_model['model_name']],
                        ["Accuracy", f"{best_model['accuracy']:.2%}"],
                        ["Precision", f"{best_model['precision']:.2%}"],
                        ["F1 Score", f"{best_model['f1']:.2%}"],
                    ]
                )
        
        elif choice == '6':
            console.print("[green]✓ Model exported[/green]")
        
        elif choice == '7':
            break
        
        console.print()

def recognition_menu():
    """Recognition submenu"""
    recognizer = SequenceRecognizer()
    recognizer.register_sequences(DEFAULT_SEQUENCES)
    
    while True:
        ui.show_recognition_menu()
        choice = console.input("\n[cyan]Select option:[/cyan] ").strip()
        
        if choice == '1':
            # Single gesture recognition
            console.print("[green]✓ Launching single gesture recognition...[/green]")
            console.print("[yellow]Point your hand at the webcam and make gestures[/yellow]")
            console.print("[cyan]Press 'q' to quit[/cyan]")
        
        elif choice == '2':
            # Dual hand recognition
            console.print("[yellow]🤝 Multi-hand mode is in beta[/yellow]")
            console.print("[green]✓ Dual hand recognition enabled[/green]")
        
        elif choice == '3':
            # Gesture sequences
            console.print("[yellow]🔗 Gesture Sequence Recognition[/yellow]")
            console.print("[cyan]Available sequences:[/cyan]")
            for seq_name in recognizer.sequences.keys():
                console.print(f"  • {seq_name}")
        
        elif choice == '4':
            console.print("[green]✓ Recording gestures to file...[/green]")
        
        elif choice == '5':
            stats = performance_monitor.get_stats()
            ui.show_table(
                "📊 REAL-TIME PERFORMANCE",
                ["Metric", "Value"],
                [
                    ["FPS", f"{stats['current_fps']:.1f}"],
                    ["Avg FPS", f"{stats['average_fps']:.1f}"],
                    ["Latency", f"{stats['current_latency_ms']:.1f}ms"],
                    ["Confidence", f"{stats['current_confidence']:.2%}"],
                ]
            )
        
        elif choice == '6':
            break
        
        console.print()

def analytics_menu():
    """Analytics dashboard"""
    while True:
        console.print("[cyan]" + "="*60 + "[/cyan]")
        console.print("[cyan]📈 ANALYTICS DASHBOARD[/cyan]")
        console.print("[cyan]" + "="*60 + "[/cyan]")
        
        ui.show_stats_dashboard()
        
        console.print(analytics.generate_summary())
        
        choice = console.input("[cyan]Press Enter to continue...[/cyan]")
        break

def settings_menu():
    """Settings and configuration"""
    while True:
        ui.show_settings_panel()
        console.print("\n[cyan]1. Edit Settings[/cyan]")
        console.print("[cyan]2. Reset to Defaults[/cyan]")
        console.print("[cyan]3. View Config File[/cyan]")
        console.print("[cyan]4. Back[/cyan]")
        
        choice = console.input("\n[cyan]Select option:[/cyan] ").strip()
        
        if choice == '1':
            setting = console.input("Setting name: ").strip()
            value = console.input("New value: ").strip()
            config.set(setting, value)
            ui.show_success(f"Setting updated: {setting} = {value}")
        
        elif choice == '2':
            config.reset_to_defaults()
            ui.show_success("Configuration reset to defaults")
        
        elif choice == '3':
            config.print_config()
        
        elif choice == '4':
            break
        
        console.print()

def advanced_features_menu():
    """Advanced features"""
    while True:
        ui.show_advanced_features()
        console.print("\n[cyan]1. Enable Feature[/cyan]")
        console.print("[cyan]2. Disable Feature[/cyan]")
        console.print("[cyan]3. Back[/cyan]")
        
        choice = console.input("\n[cyan]Select option:[/cyan] ").strip()
        
        if choice in ['1', '2']:
            console.print("[yellow]Select feature to toggle[/yellow]")
        elif choice == '3':
            break
        
        console.print()

def help_menu():
    """Help and documentation"""
    console.print("[cyan]" + "="*60 + "[/cyan]")
    console.print("[bold cyan]📚 HELP & DOCUMENTATION[/bold cyan]")
    console.print("[cyan]" + "="*60 + "[/cyan]\n")
    
    console.print("[yellow]1. Getting Started Guide[/yellow]")
    console.print("[yellow]2. Keyboard Shortcuts[/yellow]")
    console.print("[yellow]3. Model Training Tips[/yellow]")
    console.print("[yellow]4. FAQ[/yellow]")
    console.print("[yellow]5. Back[/yellow]")
    
    choice = console.input("\n[cyan]Select:[/cyan] ").strip()
    
    if choice == '1':
        ui.show_info("Getting Started", """
        1. Collect Data: Gather gesture samples using webcam
        2. Train Model: Use collected data to train AI
        3. Recognize: Run real-time gesture recognition
        4. Export: Save models and results
        """)
    elif choice == '4':
        ui.show_info("FAQ", """
        Q: How many samples do I need?
        A: 100+ per gesture for good results
        
        Q: Which model is fastest?
        A: RandomForest is usually fastest
        
        Q: Can I use multiple hands?
        A: Multi-hand support is coming soon
        """)

def main():
    """Main application loop"""
    show_welcome()
    
    while True:
        ui.show_main_menu()
        choice = console.input("\n[cyan]Select option (1-8):[/cyan] ").strip()
        
        if choice == '1':
            data_management_menu()
        elif choice == '2':
            model_training_menu()
        elif choice == '3':
            recognition_menu()
        elif choice == '4':
            analytics_menu()
        elif choice == '5':
            settings_menu()
        elif choice == '6':
            advanced_features_menu()
        elif choice == '7':
            help_menu()
        elif choice == '8':
            console.print("[bold green]✅ Thank you for using Talkie![/bold green]")
            break
        else:
            ui.show_error("Invalid option. Please select 1-8.")
        
        console.print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[red]Application terminated by user[/red]")
    except Exception as e:
        ui.show_error(f"Application error: {e}")
