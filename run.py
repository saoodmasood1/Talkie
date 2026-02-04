#!/usr/bin/env python3
"""
TALKIE - MAIN LAUNCHER
3-Step Simple Interface
"""
import os
import subprocess
import sys

def show_menu():
    """Show main menu"""
    os.system('clear' if os.name == 'posix' else 'cls')
    
    print("="*70)
    print("          🎙️  TALKIE - HAND GESTURE RECOGNITION  🎙️")
    print("="*70)
    print()
    print("  STEP 1: COLLECT TRAINING DATA")
    print("  ==============================")
    print("  Run this first to teach Talkie your hand gestures")
    print("  Shows each letter A-Z and digit 0-9")
    print("  You record 20 samples for each character")
    print()
    print("  STEP 2: TRAIN THE MODEL")
    print("  =======================")
    print("  Run this after collecting data")
    print("  Creates AI model from your recorded gestures")
    print()
    print("  STEP 3: USE TALKIE")
    print("  ==================")
    print("  Run this to recognize your gestures in real-time")
    print("  Build words from recognized letters")
    print()
    print("="*70)
    print()
    print("  1️⃣  STEP 1 - Collect Data")
    print("  2️⃣  STEP 2 - Train Model")
    print("  3️⃣  STEP 3 - Use Talkie")
    print("  ❌  Exit")
    print()
    print("="*70)
    print()

def main():
    """Main launcher"""
    while True:
        show_menu()
        choice = input("Choose option (1-3 or q to quit): ").strip().lower()
        
        print()
        
        if choice == '1':
            print("🚀 Starting STEP 1: COLLECT DATA")
            print("-" * 70)
            print("Instructions:")
            print("1. Show your hand to the camera")
            print("2. Press SPACE to start recording")
            print("3. Keep showing for each letter (A-Z, 0-9)")
            print("4. Collect 20 samples for each character")
            print("-" * 70)
            input("Press ENTER to start...")
            subprocess.run([sys.executable, 'step1_collect.py'])
            input("Press ENTER to continue...")
            
        elif choice == '2':
            print("🚀 Starting STEP 2: TRAIN MODEL")
            print("-" * 70)
            subprocess.run([sys.executable, 'step2_train.py'])
            input("Press ENTER to continue...")
            
        elif choice == '3':
            print("🚀 Starting STEP 3: USE TALKIE")
            print("-" * 70)
            subprocess.run([sys.executable, 'step3_use.py'])
            input("Press ENTER to continue...")
            
        elif choice == 'q' or choice == '4':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Try again.")
            input("Press ENTER...")

if __name__ == "__main__":
    main()
