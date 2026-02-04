#!/usr/bin/env python3
"""
Talkie - Quick Setup & Test
Verifies all dependencies and prepares the system
"""
import os
import sys

def check_dependencies():
    """Check if all required packages are installed"""
    print("=" * 60)
    print("🎙️  TALKIE - DEPENDENCY CHECK")
    print("=" * 60)
    
    dependencies = {
        'cv2': 'opencv-python',
        'mediapipe': 'mediapipe',
        'sklearn': 'scikit-learn',
        'numpy': 'numpy',
        'pandas': 'pandas',
        'pyttsx3': 'pyttsx3',
        'PIL': 'Pillow'
    }
    
    missing = []
    installed = []
    
    for module, package in dependencies.items():
        try:
            __import__(module)
            print(f"✓ {package:<25} installed")
            installed.append(package)
        except ImportError:
            print(f"✗ {package:<25} MISSING")
            missing.append(package)
    
    print()
    print("=" * 60)
    
    if missing:
        print(f"❌ Missing {len(missing)} packages:")
        for pkg in missing:
            print(f"   - {pkg}")
        print()
        print("Install missing packages with:")
        print(f"pip install {' '.join(missing)}")
        print()
        return False
    else:
        print(f"✅ All {len(installed)} dependencies installed!")
        print()
        return True

def create_directories():
    """Create necessary directories"""
    dirs = ['data', 'models']
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"✓ Created directory: {d}/")
        else:
            print(f"✓ Directory exists: {d}/")

def main():
    print()
    print("Starting Talkie Setup...")
    print()
    
    # Check dependencies
    if not check_dependencies():
        print("\n⚠️  Please install missing packages and try again.")
        sys.exit(1)
    
    # Create directories
    print("Creating directories...")
    create_directories()
    
    print()
    print("=" * 60)
    print("✅ SETUP COMPLETE!")
    print("=" * 60)
    print()
    print("You can now run:")
    print("  python main.py")
    print()
    print("Or directly run:")
    print("  python train_gui.py      (to train)")
    print("  python recognize_gui.py  (to recognize)")
    print()

if __name__ == "__main__":
    main()
