# 🎙️ Talkie - Hand Gesture Recognition

Simple, focused application to train and recognize hand gestures for English alphabet (A-Z) and digits (0-9).

## Quick Start

```bash
# Install dependencies (first time only)
pip install -r requirements.txt

# Launch the app
python main.py
```

## How to Use

### 1. **Train Model** 
   - Shows **one letter at a time** (A-Z, 0-9)
   - Show your hand gesture for each letter to the camera
   - Collect **20 samples per character** for good accuracy
   - Estimated time: 15-20 minutes

**Training Steps:**
1. Click "Start Collection"
2. Show your hand gesture clearly to the camera
3. Samples auto-collect (red dot shows collected samples)
4. Click "Next Character" when done
5. Repeat for all 36 characters (A-Z + 0-9)
6. Click "▶ Train Model" button to build the AI model
7. Model accuracy will be displayed

### 2. **Start Talkie** (Recognition)
   - Use the **trained model** to recognize gestures
   - **Green pointer** follows your index finger
   - **Big letter display** shows detected character
   - **Build words** by pressing SPACE to add letter, ENTER for space
   - **Speak button** reads your word aloud

**Recognition Controls:**
- **▶ Add Letter**: Record current gesture as a letter
- **␣ Add Space**: Add space between words
- **⌫ Delete**: Remove last character
- **🗑 Clear All**: Clear entire word
- **🔊 Speak**: Read word aloud

## Files Structure

```
Talkie/
├── main.py                 # Main launcher with 2 buttons
├── train_gui.py           # Training interface
├── recognize_gui.py       # Recognition interface
├── train_model.py         # Model trainer
├── requirements.txt       # Python dependencies
├── data/
│   └── landmarks.csv      # Training data (auto-generated)
└── models/
    └── talkie_model.p     # Trained model (auto-generated)
```

## Tips for Best Results

1. **Good Lighting**: Ensure well-lit environment
2. **Clear Gestures**: Make distinct hand shapes for each letter
3. **Consistency**: Train gestures from same distance and angle
4. **Samples**: Collect all 20 samples for better accuracy
5. **Webcam**: Ensure camera is working properly

## System Requirements

- Python 3.7+
- Webcam
- 100MB disk space (for model and data)
- Internet (first install only, for dependencies)


