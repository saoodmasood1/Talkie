#!/usr/bin/env python3
"""
TALKIE - STARTUP GUIDE
Complete setup and ready to use!
"""

def show_welcome():
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║                  🎙️  TALKIE - SIGN LANGUAGE AI 🎙️               ║
║                                                                   ║
║          Real-time Hand Gesture Recognition & Speech             ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
""")

def show_menu():
    print("""
📋 WHAT WOULD YOU LIKE TO DO?

1️⃣  LEARN HOW TO USE TALKIE
2️⃣  READ DETAILED GUIDE
3️⃣  START USING TALKIE
4️⃣  VERIFY SETUP
5️⃣  EXIT

""")

def show_quick_start():
    print("""
╔════════════════════════════════════════════════════════════════╗
║              ⚡ QUICK START (3 Easy Steps)                    ║
╚════════════════════════════════════════════════════════════════╝

STEP 1️⃣  - COLLECT GESTURE DATA
   └─ Run: python main.py → Option 1
   └─ Show your hand to the webcam
   └─ Make consistent gestures (100+ samples per gesture)

STEP 2️⃣  - TRAIN THE MODEL
   └─ Run: python main.py → Option 2
   └─ System trains on collected data
   └─ Shows accuracy percentage

STEP 3️⃣  - LAUNCH TALKIE
   └─ Run: python main.py → Option 3
   └─ Point hand at webcam
   └─ Make trained gestures
   └─ Listen to the speech output!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  IMPORTANT NOTES:

• FIRST TIME? Run this first:
   python quick_setup.py
   
  This creates sample data so you can immediately test the system!

• WEBCAM REQUIRED for data collection and recognition

• GOOD LIGHTING helps with hand detection

• CONSISTENT GESTURES improve accuracy

• COLLECT 100+ SAMPLES PER GESTURE for best results

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

def show_how_it_works():
    print("""
╔════════════════════════════════════════════════════════════════╗
║              🔍 HOW TALKIE WORKS (Technical Overview)          ║
╚════════════════════════════════════════════════════════════════╝

DETECTION PIPELINE:
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  Webcam Feed                                               │
│      ⬇️                                                     │
│  MediaPipe Hand Detection (21 landmarks per hand)         │
│      ⬇️                                                     │
│  Feature Vector (63 dimensions: 21 joints × 3 coords)    │
│      ⬇️                                                     │
│  Machine Learning (Random Forest Classifier)              │
│      ⬇️                                                     │
│  Temporal Smoothing (10-frame buffer)                     │
│      ⬇️                                                     │
│  Gesture Confirmed (when buffer reaches consensus)        │
│      ⬇️                                                     │
│  Text-to-Speech Output (pyttsx3)                          │
│                                                             │
└─────────────────────────────────────────────────────────────┘

STABILITY ALGORITHM:

  Problem: Raw predictions "flicker" due to noise
  
  Solution: Temporal Smoothing Buffer
  
  ┌─────────────────────────────────────────┐
  │  Frame 1: HELLO  ✓                      │
  │  Frame 2: HELLO  ✓                      │
  │  Frame 3: HELLO  ✓                      │
  │  Frame 4: HELLO  ✓                      │
  │  Frame 5: HELLO  ✓                      │
  │  Frame 6: HELLO  ✓                      │
  │  Frame 7: HELLO  ✓                      │
  │  Frame 8: HELLO  ✓                      │
  │  Frame 9: HELLO  ✓                      │
  │  Frame 10: HELLO ✓ → SPEAK!             │
  └─────────────────────────────────────────┘

TRAINING PROCESS:

  Your Data (collected gestures)
      ⬇️
  Split (80% train, 20% test)
      ⬇️
  Random Forest Training (100 decision trees)
      ⬇️
  Validation & Accuracy Check
      ⬇️
  Model Saved (models/talkie_model.p)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

def show_commands():
    print("""
╔════════════════════════════════════════════════════════════════╗
║                    ⌨️  QUICK COMMANDS                        ║
╚════════════════════════════════════════════════════════════════╝

NORMAL USAGE:
  python main.py                  Run main menu

DATA COLLECTION:
  python main.py → Option 1       Collect custom gestures
  python quick_setup.py           Create sample data (demo)

MODEL TRAINING:
  python main.py → Option 2       Train on collected data

REAL-TIME RECOGNITION:
  python main.py → Option 3       Launch recognition system

PROJECT STATUS:
  python -c "exec(open('startup.py').read())" → 4

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

FILE LOCATIONS:

Data:              data/landmarks.csv
Model:             models/talkie_model.p
Main Script:       src/talkie_main.py
Data Collection:   src/collect_data.py
Training Script:   src/train_model.py

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

def show_troubleshooting():
    print("""
╔════════════════════════════════════════════════════════════════╗
║              🔧 TROUBLESHOOTING & FAQ                          ║
╚════════════════════════════════════════════════════════════════╝

❓ Q: I don't have a trained model yet
   A: Run → python quick_setup.py
      Creates sample data + trains model in 30 seconds!

❓ Q: Hand detection not working
   A: • Check webcam is connected
      • Ensure good lighting
      • No other app using webcam
      • Try: python -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"

❓ Q: Poor gesture recognition accuracy
   A: • Collect more samples (200+)
      • Be consistent with gesture shapes
      • Ensure clear lighting
      • Retrain after collecting more data

❓ Q: No sound output
   A: • Check Windows volume settings
      • Ensure speakers/headphones connected
      • Test: python -c "import pyttsx3; e=pyttsx3.init(); e.say('test'); e.runAndWait()"

❓ Q: How do I add new gestures?
   A: 1. Run main.py → Option 1
      2. Enter gesture name (e.g., "THUMBSUP")
      3. Collect 100+ samples
      4. Run main.py → Option 2 (retrain)
      5. Test with main.py → Option 3

❓ Q: Can I use this on a weak computer?
   A: • Reduce frame resolution
      • Lower video FPS
      • Use fewer ML trees
      • Close other applications

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

def show_files():
    print("""
╔════════════════════════════════════════════════════════════════╗
║              📁 PROJECT FILES & STRUCTURE                      ║
╚════════════════════════════════════════════════════════════════╝

Talkie/
│
├── 📄 main.py                 Main menu interface
├── 📄 startup.py              This file (info & help)
├── 📄 quick_setup.py          Fast setup for testing
├── 📄 download_model.py       Download MediaPipe models
│
├── 📚 GUIDE.md                Detailed usage guide
├── 📚 README.md               Project overview
│
├── 📂 src/                    Source code
│   ├── collect_data.py        Collect hand gestures
│   ├── train_model.py         Train ML classifier
│   └── talkie_main.py         Real-time recognition
│
├── 💾 data/                   Training data
│   └── landmarks.csv          Hand landmarks (created after collection)
│
└── 🧠 models/                 ML models
    └── talkie_model.p         Trained model (pickle format)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

def main():
    show_welcome()
    
    while True:
        show_menu()
        choice = input("👉 Select an option (1-5): ").strip()
        
        if choice == '1':
            show_quick_start()
        elif choice == '2':
            show_how_it_works()
        elif choice == '3':
            print("\n🚀 Launching Talkie...\n")
            import os
            os.system('python main.py')
            show_welcome()
        elif choice == '4':
            show_files()
            show_commands()
        elif choice == '5':
            print("\n✅ Goodbye! Good luck with Talkie!\n")
            break
        else:
            print("❌ Invalid option. Please select 1-5.\n")

if __name__ == "__main__":
    main()
