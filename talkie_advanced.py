"""
TALKIE ADVANCED - Main Application
Feature-rich Sign Language Recognition System
"""
import sys
import time
import cv2
import numpy as np
from datetime import datetime
from advanced_ui import AdvancedUI, Icons, Colors
from advanced_analytics import Analytics, PerformanceMonitor
from advanced_trainer import AdvancedTrainer, DataAugmentation
from advanced_model_manager import ModelManager, GestureLibrary
import pickle

try:
    from mediapipe import solutions
    hands = solutions.hands
    drawing_utils = solutions.drawing_utils
    MEDIAPIPE_AVAILABLE = True
except:
    MEDIAPIPE_AVAILABLE = False

class TalkieAdvanced:
    """Advanced Talkie application"""
    
    def __init__(self):
        self.ui = AdvancedUI()
        self.analytics = Analytics()
        self.model_manager = ModelManager()
        self.gesture_library = GestureLibrary()
        self.performance_monitor = PerformanceMonitor()
        self.hand_detector = None
        self.current_model = None
        self.running = False
        
        if MEDIAPIPE_AVAILABLE:
            self.hand_detector = hands.Hands(
                static_image_mode=False,
                max_num_hands=1,
                min_detection_confidence=0.7
            )
    
    def show_main_menu(self):
        """Display main menu"""
        while True:
            self.ui.show_header("TALKIE ADVANCED", "🎙️ Sign Language Recognition System")
            
            options = {
                '1': '📷 Collect Gesture Data',
                '2': '🧠 Train Model',
                '3': '⚙️  Advanced Training',
                '4': '🎯 Real-time Recognition',
                '5': '📊 View Analytics',
                '6': '🗂️  Gesture Library',
                '7': '🔧 Settings',
                '8': '❌ Exit'
            }
            
            self.ui.show_menu(options, "Main Menu")
            choice = input("👉 Select option: ").strip()
            
            if choice == '1':
                self.collect_data_advanced()
            elif choice == '2':
                self.train_model_basic()
            elif choice == '3':
                self.train_model_advanced()
            elif choice == '4':
                self.run_recognition()
            elif choice == '5':
                self.show_analytics()
            elif choice == '6':
                self.manage_gesture_library()
            elif choice == '7':
                self.settings_menu()
            elif choice == '8':
                self.ui.show_success("Goodbye!")
                break
            else:
                self.ui.show_error("Invalid option")
            
            input("\nPress Enter to continue...")
    
    def collect_data_advanced(self):
        """Advanced data collection"""
        self.ui.show_header("Advanced Data Collection", "Enhanced gesture capture")
        
        if not MEDIAPIPE_AVAILABLE:
            self.ui.show_error("MediaPipe not available")
            return
        
        gesture_name = input("👉 Enter gesture name: ").strip().upper()
        if not gesture_name:
            return
        
        num_samples = input("👉 Number of samples (default 100): ").strip()
        try:
            num_samples = int(num_samples) if num_samples else 100
        except:
            num_samples = 100
        
        self.ui.show_info(f"Starting collection for '{gesture_name}'...")
        self.ui.show_info("Press 'q' to start, 'q' again to stop, 'ESC' to cancel")
        
        # Gesture library integration
        if gesture_name not in self.gesture_library.list_gestures():
            desc = input("Enter description (optional): ").strip()
            category = input("Enter category (default: general): ").strip() or "general"
            self.gesture_library.add_gesture(gesture_name, desc, category)
    
    def train_model_basic(self):
        """Basic model training"""
        self.ui.show_header("Train Model", "Basic training mode")
        
        trainer = AdvancedTrainer()
        X, y = trainer.load_and_preprocess_data()
        
        if X is None:
            return
        
        model, metrics = trainer.train_model(X, y, 'rf')
        
        if model:
            self.current_model = model
            self.ui.show_success("Model trained and ready!")
    
    def train_model_advanced(self):
        """Advanced model training"""
        self.ui.show_header("Advanced Training", "Multiple algorithms & optimization")
        
        options = {
            '1': 'Compare Algorithms',
            '2': 'Hyperparameter Tuning',
            '3': 'Data Augmentation',
            '4': 'Cross-Validation',
            '5': 'Back'
        }
        
        self.ui.show_menu(options, "Advanced Training")
        choice = input("👉 Select option: ").strip()
        
        if choice == '1':
            trainer = AdvancedTrainer()
            X, y = trainer.load_and_preprocess_data()
            if X is not None:
                trainer.compare_algorithms(X, y)
        elif choice == '2':
            self.ui.show_info("Hyperparameter tuning...")
            # Implement tuning
        elif choice == '3':
            self.ui.show_info("Augmenting dataset...")
            # Implement augmentation
    
    def run_recognition(self):
        """Run real-time recognition"""
        self.ui.show_header("Real-time Recognition", "Live gesture recognition")
        
        if not MEDIAPIPE_AVAILABLE:
            self.ui.show_error("MediaPipe not available")
            return
        
        if self.current_model is None:
            self.ui.show_error("No model loaded. Train a model first.")
            return
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            self.ui.show_error("Webcam not available")
            return
        
        self.ui.show_success("Recognition started. Press 'q' to exit.")
        
        # Recognition loop
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process frame
            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hand_detector.process(rgb_frame)
            
            # Display info
            cv2.putText(frame, "Press 'q' to exit", (50, 50),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            cv2.imshow('Talkie Advanced - Recognition', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    def show_analytics(self):
        """Show analytics dashboard"""
        self.ui.show_header("Analytics Dashboard", "System Performance & Statistics")
        
        stats = self.analytics.get_session_summary()
        gesture_stats = self.analytics.get_gesture_stats()
        
        self.ui.show_stats({
            'Total Sessions': stats.get('total_sessions', 0),
            'Overall Accuracy': f"{self.analytics.get_overall_accuracy():.2f}%",
            'Total Gestures Logged': len(gesture_stats),
            'Success Rate': f"{stats.get('success_rate', 0):.2f}%"
        })
        
        if gesture_stats:
            self.ui.show_info("\n📊 Per-Gesture Statistics:")
            for gesture, data in gesture_stats.items():
                self.ui.show_gesture_preview(
                    gesture,
                    data.get('samples', 0),
                    data.get('accuracy', 0)
                )
    
    def manage_gesture_library(self):
        """Manage gesture library"""
        self.ui.show_header("Gesture Library", "Manage your gestures")
        
        gestures = self.gesture_library.list_gestures()
        
        if not gestures:
            self.ui.show_info("No gestures in library yet.")
            return
        
        options = {
            str(i+1): f"{name} ({g.get('category', 'general')})"
            for i, (name, g) in enumerate(gestures.items())
        }
        options['0'] = 'Back'
        
        self.ui.show_menu(options, "Select Gesture")
        choice = input("👉 Select: ").strip()
    
    def settings_menu(self):
        """Settings menu"""
        self.ui.show_header("Settings", "Configure Talkie Advanced")
        
        options = {
            '1': 'Buffer Size',
            '2': 'Detection Confidence',
            '3': 'TTS Speed',
            '4': 'Data Location',
            '5': 'Back'
        }
        
        self.ui.show_menu(options, "Settings")
        choice = input("👉 Select: ").strip()

def main():
    """Main entry point"""
    try:
        app = TalkieAdvanced()
        app.show_main_menu()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
