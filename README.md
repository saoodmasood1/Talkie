"""
README - Talkie Project Setup

Talkie is a Sign-to-Speech (S2S) Pipeline using MediaPipe and Machine Learning.

PROJECT STRUCTURE:
- src/collect_data.py - Collects hand landmark data from webcam
- src/train_model.py - Trains RandomForest classifier on collected data
- src/talkie_main.py - Real-time sign recognition with TTS output
- main.py - Main menu interface
- data/landmarks.csv - Training data storage
- models/talkie_model.p - Trained model (pickle file)

DEPENDENCIES:
- opencv-python: Computer vision
- mediapipe: Hand landmark detection
- scikit-learn: Machine learning classifier
- pandas: Data processing
- pyttsx3: Text-to-speech
- numpy: Numerical computations

QUICK START:

1. Start the application:
   python main.py

2. Follow the menu:
   - Option 1: Collect hand gesture data (webcam required)
   - Option 2: Train the AI model
   - Option 3: Run real-time sign recognition

DATA COLLECTION:
- Present your hand to the webcam
- Keep gestures consistent
- Collect ~100 samples per sign/word
- Data is stored in data/landmarks.csv

TRAINING:
- Requires collected data with at least 2 different gestures
- Uses RandomForest Classifier (100 trees)
- Trains on 80%, validates on 20% of data
- Accuracy is displayed after training

INFERENCE:
- Real-time webcam feed
- Buffer of 10 frames for stability
- Only speaks when gesture is held consistently
- Press 'q' to exit

TROUBLESHOOTING:

Issue: "hand_landmarker.task not found"
Solution: This is a known issue with the current MediaPipe version.
         The code will fallback to available hand detection methods.

Issue: No webcam detected
Solution: Ensure your webcam is connected and no other app is using it.

Issue: Poor detection accuracy  
Solution: Ensure good lighting and clear hand gestures in frame.

Issue: TTS not speaking
Solution: Check Windows sound settings and ensure speakers are enabled.
"""
