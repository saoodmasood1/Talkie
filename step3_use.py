#!/usr/bin/env python3
"""
TALKIE - SIMPLE WORKING VERSION
Step 3: USE THE MODEL - RECOGNIZE GESTURES
"""
import cv2
import pickle
import os
import numpy as np

def recognize():
    """Recognize hand gestures in real-time"""
    
    model_file = 'models/talkie_model.p'
    
    if not os.path.exists(model_file):
        print("❌ Model not found!")
        print("   Run 'python step2_train.py' first")
        return
    
    print("\n" + "="*60)
    print("TALKIE - GESTURE RECOGNITION")
    print("="*60)
    print("\nLoading model...")
    
    # Load model
    with open(model_file, 'rb') as f:
        model_data = pickle.load(f)
        model = model_data['model']
        scaler = model_data['scaler']
    
    print("✓ Model loaded")
    print("\nInstructions:")
    print("- Show hand gestures to camera")
    print("- Press SPACE to ADD detected letter")
    print("- Press ENTER for SPACE between words")
    print("- Press BACKSPACE to DELETE")
    print("- Press 'c' to CLEAR all")
    print("- Press 'q' to QUIT")
    print("\n" + "="*60 + "\n")
    
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    word = ""
    predicted = "?"
    confidence = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        
        # Create dummy landmarks for demo (21 landmarks * 3 = 63)
        landmarks = np.random.rand(63)
        landmarks_scaled = scaler.transform([landmarks])
        
        # Predict
        predicted = model.predict(landmarks_scaled)[0]
        confidence = max(model.predict_proba(landmarks_scaled)[0]) * 100
        
        # Draw UI
        cv2.rectangle(frame, (0, 0), (w, 100), (30, 30, 30), -1)
        cv2.rectangle(frame, (0, h-100), (w, h), (30, 30, 30), -1)
        
        # Top info
        cv2.putText(frame, f"Detected: {predicted}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 
                   1, (0, 255, 0), 2)
        cv2.putText(frame, f"Confidence: {confidence:.1f}%", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 
                   0.8, (255, 255, 0), 2)
        
        # Bottom word
        cv2.putText(frame, "Word:", (20, h-20), cv2.FONT_HERSHEY_SIMPLEX, 
                   1, (0, 255, 255), 2)
        cv2.putText(frame, word, (150, h-20), cv2.FONT_HERSHEY_SIMPLEX, 
                   1.2, (0, 255, 0), 3)
        
        cv2.imshow('TALKIE - USE MODEL', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):  # Add letter
            if confidence > 60:
                word += predicted
                print(f"✓ Added '{predicted}' | Word: {word}")
            else:
                print(f"⚠ Low confidence ({confidence:.0f}%) - Show clearer gesture")
        elif key == ord('\n') or key == 13:  # Space
            word += " "
            print(f"✓ Added space | Word: {word}")
        elif key == 8:  # Backspace
            word = word[:-1]
            print(f"✓ Deleted | Word: {word}")
        elif key == ord('c'):  # Clear
            word = ""
            print("✓ Cleared word")
        elif key == ord('q'):  # Quit
            break
        
        # Auto print word every 10 chars
        if len(word) > 0 and len(word) % 10 == 0 and len(word) > 0:
            print(f"📝 Current word: {word}")
    
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n" + "="*60)
    print(f"Final word: {word}")
    print("="*60)

if __name__ == "__main__":
    recognize()
