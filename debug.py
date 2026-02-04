#!/usr/bin/env python3
"""
Talkie - Debug Launcher
Tests each component
"""
import sys
import os

print("🔧 TALKIE DEBUG MODE")
print("=" * 60)

# Test 1: Hand Detector
print("\n1. Testing Hand Detector...")
try:
    from hand_detector import HandDetector
    detector = HandDetector()
    print("   ✓ Hand Detector initialized")
except Exception as e:
    print(f"   ✗ Error: {e}")
    sys.exit(1)

# Test 2: Directory structure
print("\n2. Checking directories...")
dirs = ['data', 'models']
for d in dirs:
    if os.path.exists(d):
        print(f"   ✓ {d}/ exists")
    else:
        os.makedirs(d)
        print(f"   ✓ Created {d}/")

# Test 3: Import GUI modules
print("\n3. Testing GUI modules...")
try:
    import tkinter as tk
    print("   ✓ tkinter imported")
except Exception as e:
    print(f"   ✗ tkinter error: {e}")
    sys.exit(1)

# Test 4: Launch main app
print("\n4. Launching main application...")
try:
    from main import TalkieLauncher
    print("   ✓ Main app module loaded")
    print("\n" + "=" * 60)
    print("✅ ALL CHECKS PASSED - Launching GUI...")
    print("=" * 60 + "\n")
    
    root = tk.Tk()
    app = TalkieLauncher(root)
    root.mainloop()
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
