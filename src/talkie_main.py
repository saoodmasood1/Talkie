import cv2
import pickle
import numpy as np
import pyttsx3
import threading
import os

"""
TALKIE MAIN - Real-time Sign Recognition with TTS
"""

# --- INITIALIZATION ---
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# Initialize MediaPipe hand detector
try:
    from mediapipe import solutions
    hands = solutions.hands
    drawing_utils = solutions.drawing_utils
    
    hand_detector = hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.7
    )
    print("✓ MediaPipe hand detection initialized")
    USE_HAND_DETECTION = True
except Exception as e:
    print(f"✗ Could not initialize hand detection: {e}")
    print("  Running in demo mode (no hand detection)")
    USE_HAND_DETECTION = False

# Load the trained model
try:
    with open('models/talkie_model.p', 'rb') as f:
        model_dict = pickle.load(f)
    print("✓ Model loaded successfully")
except FileNotFoundError:
    print("✗ Error: 'models/talkie_model.p' not found!")
    print("  Please run: python main.py -> Option 1 (Collect Data) -> Option 2 (Train AI)")
    exit(1)
except Exception as e:
    print(f"✗ Error loading model: {e}")
    exit(1)

def speak(text):
    """Voice output function"""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

# --- MAIN INFERENCE LOOP ---
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("✗ Error: Could not open webcam")
    exit(1)

last_spoken = ""
word_buffer = []
BUFFER_SIZE = 10  # Number of frames to confirm a word

print("\n=== TALKIE RUNNING ===")
print("Press 'q' to quit")
print("Making consistent hand gestures to trigger speech...\n")

frame_count = 0

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        frame = cv2.flip(frame, 1)  # Selfie view
        
        # Convert to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        predicted_word = None
        confidence = 0.0
        
        if USE_HAND_DETECTION:
            try:
                results = hand_detector.process(rgb_frame)
                
                if results.multi_hand_landmarks:
                    for hand_landmarks in results.multi_hand_landmarks:
                        # Draw the hand skeleton
                        try:
                            drawing_utils.draw_landmarks(
                                frame, 
                                hand_landmarks, 
                                hands.HAND_CONNECTIONS
                            )
                        except:
                            pass
                        
                        # Extract landmark coordinates (21 points, x,y,z each = 63 values)
                        landmarks = []
                        for lm in hand_landmarks.landmark:
                            landmarks.extend([lm.x, lm.y, lm.z])
                        
                        # Make prediction
                        try:
                            prediction = model_dict.predict([landmarks])
                            predicted_word = prediction[0]
                        except Exception as e:
                            print(f"Prediction error: {e}")
                            continue
            except Exception as e:
                print(f"Hand detection error: {e}")
        else:
            # Demo mode - random predictions
            if frame_count % 30 == 0:  # Every 30 frames
                predicted_word = np.random.choice(['HELLO', 'GOODBYE', 'THANKS'])
        
        # Buffer and smoothing logic
        if predicted_word:
            word_buffer.append(predicted_word)
            if len(word_buffer) > BUFFER_SIZE:
                word_buffer.pop(0)
            
            # Check if buffer is unanimous
            if len(word_buffer) == BUFFER_SIZE and all(x == word_buffer[0] for x in word_buffer):
                confirmed_word = word_buffer[0]
                
                # Display confirmed word on screen
                cv2.putText(frame, f"DETECTED: {confirmed_word}", (50, 100), 
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
                
                # Speak only if different from last word
                if confirmed_word != last_spoken:
                    last_spoken = confirmed_word
                    print(f"🎙️  Speaking: {confirmed_word}")
                    threading.Thread(target=speak, args=(confirmed_word,), daemon=True).start()
                    word_buffer.clear()  # Reset buffer after speaking
        
        # Display buffer status
        buffer_status = f"Buffer: {len(word_buffer)}/{BUFFER_SIZE}"
        cv2.putText(frame, buffer_status, (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 0), 2)
        
        cv2.putText(frame, "Press 'q' to quit", (50, frame.shape[0] - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 2)
        
        cv2.imshow('Talkie - Sign Language Interpreter', frame)
        
        # Quit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("\nInterrupted by user")

finally:
    cap.release()
    cv2.destroyAllWindows()
    print("✓ Talkie closed successfully")
