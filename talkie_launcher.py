#!/usr/bin/env python3
"""
TALKIE ADVANCED - Main Launcher
Entry point for the advanced application
"""
import os
import sys
import time
from advanced_ui import AdvancedUI, Icons, Colors
from advanced_config import Config, ProfileManager, PresetManager
from advanced_analytics import Analytics

def show_splash():
    """Show splash screen"""
    ui = AdvancedUI()
    ui.console.clear()
    
    splash = """
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║                  🎙️  TALKIE ADVANCED 2.0  🎙️                ║
    ║                                                                ║
    ║            AI-Powered Sign Language Recognition               ║
    ║                                                                ║
    ║  Real-time Hand Gesture Detection & Speech Synthesis          ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """
    
    ui.console.print(splash, style="bold cyan")
    time.sleep(1)

def show_startup_menu():
    """Show startup menu"""
    ui = AdvancedUI()
    
    options = {
        '1': f'{Icons.BRAIN} Launch Talkie Advanced',
        '2': f'{Icons.SETTINGS} Configuration & Presets',
        '3': f'{Icons.CHART} View Analytics & Reports',
        '4': f'{Icons.FOLDER} Manage Profiles',
        '5': f'{Icons.INFO} About & Help',
        '6': f'{Icons.ERROR} Exit'
    }
    
    ui.show_menu(options, "Startup Menu")
    choice = input("👉 Select option (1-6): ").strip()
    return choice

def launch_main_app():
    """Launch main application"""
    try:
        from talkie_advanced import TalkieAdvanced
        app = TalkieAdvanced()
        app.show_main_menu()
    except ImportError:
        ui = AdvancedUI()
        ui.show_error("Cannot import TalkieAdvanced. Check installation.")
    except Exception as e:
        ui = AdvancedUI()
        ui.show_error(f"Error launching app: {e}")

def show_config_menu():
    """Show configuration menu"""
    ui = AdvancedUI()
    config = Config()
    
    ui.show_header("Configuration & Presets", "Customize your experience")
    
    options = {
        '1': 'Apply Preset',
        '2': 'View Current Config',
        '3': 'Edit Settings',
        '4': 'Reset to Defaults',
        '5': 'Back'
    }
    
    ui.show_menu(options, "Configuration Menu")
    choice = input("👉 Select option: ").strip()
    
    if choice == '1':
        presets = PresetManager.list_presets()
        ui.show_info("Available presets:")
        for i, preset in enumerate(presets, 1):
            ui.console.print(f"  {i}. {preset}")
        
        preset_choice = input("Select preset: ").strip()
        try:
            preset_name = presets[int(preset_choice) - 1]
            PresetManager.apply_preset(config, preset_name)
            ui.show_success(f"Preset '{preset_name}' applied!")
        except:
            ui.show_error("Invalid selection")
    
    elif choice == '2':
        ui.show_info("Current Configuration:")
        current_config = config.config
        ui.ui.show_stats({
            'Detection Confidence': config.get('detection.min_confidence'),
            'Buffer Size': config.get('recognition.buffer_size'),
            'TTS Rate': config.get('tts.rate'),
            'Default Model': config.get('training.default_model')
        })

def show_analytics_menu():
    """Show analytics menu"""
    ui = AdvancedUI()
    analytics = Analytics()
    
    ui.show_header("Analytics & Reports", "System Performance")
    
    stats = analytics.get_session_summary()
    gesture_stats = analytics.get_gesture_stats()
    best_model = analytics.get_best_model()
    
    ui.ui.show_stats({
        'Total Sessions': stats.get('total_sessions', 0),
        'Overall Accuracy': f"{analytics.get_overall_accuracy():.2f}%",
        'Gestures Trained': len(gesture_stats),
        'Success Rate': f"{stats.get('success_rate', 0):.2f}%"
    })
    
    if best_model:
        ui.show_info(f"\n🏆 Best Model: {best_model.get('accuracy', 0):.2f}% accuracy")

def show_profiles_menu():
    """Show profiles menu"""
    ui = AdvancedUI()
    pm = ProfileManager()
    
    ui.show_header("Profile Manager", "Manage user profiles")
    
    options = {
        '1': 'Create New Profile',
        '2': 'Load Profile',
        '3': 'Delete Profile',
        '4': 'List Profiles',
        '5': 'Back'
    }
    
    ui.show_menu(options, "Profiles Menu")
    choice = input("👉 Select option: ").strip()
    
    if choice == '1':
        name = input("Profile name: ").strip()
        if name:
            pm.create_profile(name)
            ui.show_success(f"Profile '{name}' created!")
    
    elif choice == '4':
        profiles = pm.list_profiles()
        if profiles:
            ui.show_info("Available profiles:")
            for p in profiles:
                ui.console.print(f"  • {p.get('name')} - {p.get('description', 'No description')}")
        else:
            ui.show_info("No profiles yet.")

def show_about():
    """Show about information"""
    ui = AdvancedUI()
    
    about_text = """
    ╔════════════════════════════════════════════════════════════════╗
    ║                    TALKIE ADVANCED 2.0                         ║
    ╠════════════════════════════════════════════════════════════════╣
    ║                                                                ║
    ║  FEATURES:                                                    ║
    ║  ✓ Real-time hand gesture recognition                        ║
    ║  ✓ Multiple ML algorithms (RF, GB, SVM)                      ║
    ║  ✓ Advanced analytics and reporting                          ║
    ║  ✓ Profile management                                        ║
    ║  ✓ Configuration presets                                     ║
    ║  ✓ Text-to-speech output                                    ║
    ║  ✓ Data augmentation                                         ║
    ║  ✓ Cross-validation support                                  ║
    ║                                                                ║
    ║  TECHNOLOGY STACK:                                            ║
    ║  • Python 3.13+                                               ║
    ║  • MediaPipe (Hand Detection)                                 ║
    ║  • Scikit-learn (ML)                                          ║
    ║  • Rich (UI Framework)                                        ║
    ║  • OpenCV (Computer Vision)                                   ║
    ║  • pyttsx3 (Text-to-Speech)                                  ║
    ║                                                                ║
    ║  VERSION: 2.0                                                  ║
    ║  STATUS: Ready for Production                                 ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """
    
    ui.console.print(about_text, style="cyan")

def main():
    """Main entry point"""
    show_splash()
    
    while True:
        try:
            choice = show_startup_menu()
            
            if choice == '1':
                launch_main_app()
            elif choice == '2':
                show_config_menu()
            elif choice == '3':
                show_analytics_menu()
            elif choice == '4':
                show_profiles_menu()
            elif choice == '5':
                show_about()
            elif choice == '6':
                ui = AdvancedUI()
                ui.show_success("Thank you for using Talkie Advanced!")
                break
            else:
                ui = AdvancedUI()
                ui.show_error("Invalid option")
            
            input("\n👉 Press Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\n❌ Application interrupted")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    main()
