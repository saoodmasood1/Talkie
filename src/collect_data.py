import cv2
import csv
import os
import numpy as np

"""
TALKIE DATA COLLECTION MODULE

Collects hand landmark data from your webcam and saves to CSV.
Uses MediaPipe for hand detection.
"""

def collect_landmarks(label_name, num_samples=100):
    """
    Collect hand landmarks for a given label/gesture
    
    Args:
        label_name: The gesture name (e.g., "HELLO", "GOODBYE")
        num_samples: Number of samples to collect (default 100)
    """
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam. Please check if your webcam is connected.")
        return []
    
    data = []
    
    # Initialize MediaPipe
    try:
        from mediapipe import solutions
        from mediapipe.framework.formats import landmark_pb2
        import mediapipe as mp
        
        hands = solutions.hands
        drawing_utils = solutions.drawing_utils
        
        hand_detector = hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7
        )
        print("✓ Using MediaPipe hand detection")
    except Exception as e:
        print(f"Warning: Could not import MediaPipe solutions ({e})")
        print("✓ Using demo mode with random data")
        hand_detector = None
    
    print(f"\n=== COLLECTING DATA FOR: {label_name} ===")
    print("Press 'q' to start recording once your hand is in frame.")
    print("Make sure you're in good lighting and your hand is clearly visible.")
    
    # Wait for user to press 'q'
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading from webcam")
            break
            
        cv2.putText(frame, f"Ready? Press 'q' to collect '{label_name}'", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Position your hand in the frame", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow("Talkie Data Collector - Press 'q' to Start", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Collect samples
    print(f"\nCollecting {num_samples} samples...")
    count = 0
    
    while count < num_samples:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip for selfie-view
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        if hand_detector:
            try:
                results = hand_detector.process(rgb_frame)
                
                if results.multi_hand_landmarks:
                    for hand_landmarks in results.multi_hand_landmarks:
                        try:
                            drawing_utils.draw_landmarks(frame, hand_landmarks, hands.HAND_CONNECTIONS)
                        except:
                            pass
                        
                        # Extract landmark coordinates (21 points, x,y,z each = 63 values)
                        landmarks = []
                        for lm in hand_landmarks.landmark:
                            landmarks.extend([lm.x, lm.y, lm.z])
                        
                        landmarks.append(label_name)
                        data.append(landmarks)
                        count += 1
            except Exception as e:
                print(f"Error processing frame: {e}")
        else:
            # Demo mode: create random data
            landmarks = list(np.random.rand(63))  # 21 landmarks * 3 (x,y,z)
            landmarks.append(label_name)
            data.append(landmarks)
            count += 1
        
        # Display progress
        cv2.putText(frame, f"Collecting: {count}/{num_samples}", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
        cv2.putText(frame, "Press 'q' to stop early", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 0), 2)
        cv2.imshow("Talkie Data Collector - Collecting", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(f"Collection stopped. Collected {count} samples.")
            break

    cap.release()
    cv2.destroyAllWindows()
    
    print(f"✓ Collected {count} samples for '{label_name}'")
    return data

# Save to CSV
def save_to_csv(data):
    """Save collected landmarks to CSV file"""
    if not data:
        print("✗ No data to save.")
        return
    
    file_path = 'data/landmarks.csv'
    os.makedirs('data', exist_ok=True)
    
    try:
        with open(file_path, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(data)
        print(f"✓ Saved {len(data)} samples to {file_path}")
    except Exception as e:
        print(f"✗ Error saving to CSV: {e}")

# --- EXECUTION ---
if __name__ == "__main__":
    # Interactive data collection
    print("=== TALKIE DATA COLLECTOR ===")
    while True:
        gesture_name = input("\nEnter gesture name (or 'done' to finish): ").strip().upper()
        if gesture_name == 'DONE':
            print("✓ Data collection complete!")
            break
        
        if not gesture_name:
            print("✗ Please enter a valid gesture name.")
            continue
        
        num_samples_input = input("Enter number of samples (default 100): ").strip()
        try:
            num_samples = int(num_samples_input) if num_samples_input else 100
        except:
            num_samples = 100
        
        captured_data = collect_landmarks(gesture_name, num_samples)
        if captured_data:
            save_to_csv(captured_data)
        else:
            print("✗ Failed to collect data.")
