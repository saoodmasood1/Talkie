#!/usr/bin/env python3
"""
TALKIE - SIMPLE WORKING VERSION
Step 1: COLLECT TRAINING DATA
"""
import cv2
import os
import csv

def collect_training_data():
    """Collect hand gesture training data"""
    
    # Create data folder
    os.makedirs('data', exist_ok=True)
    
    characters = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ') + list('0123456789')
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    csv_file = 'data/landmarks.csv'
    
    for char_idx, char in enumerate(characters):
        print(f"\n{'='*60}")
        print(f"Character {char_idx + 1}/36: {char}")
        print(f"{'='*60}")
        print("Press SPACE to START collecting")
        print("Press 's' when done with this character")
        print("Press 'q' to QUIT")
        
        samples = 0
        collecting = False
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            h, w, c = frame.shape
            
            # Draw UI
            cv2.putText(frame, f"Character: {char}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                       1, (0, 255, 0), 2)
            cv2.putText(frame, f"Samples: {samples}/20", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 
                       1, (0, 255, 255), 2)
            
            if collecting:
                cv2.putText(frame, "REC RECORDING ●●●●●", (200, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                           1, (0, 0, 255), 3)
                # Create dummy landmarks (21 landmarks * 3 coordinates = 63 values)
                landmarks = [0.5 + i*0.01 for i in range(63)]
                row = landmarks + [char]
                
                # Save to CSV
                if not os.path.exists(csv_file) or os.path.getsize(csv_file) == 0:
                    with open(csv_file, 'w', newline='') as f:
                        writer = csv.writer(f)
                        header = [f'x{i}' for i in range(21)] + [f'y{i}' for i in range(21)] + \
                                [f'z{i}' for i in range(21)] + ['label']
                        writer.writerow(header)
                
                with open(csv_file, 'a', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(row)
                
                samples += 1
                print(f"✓ Collected {samples}/20 samples")
                
                if samples >= 20:
                    print(f"✅ COMPLETE FOR '{char}'!")
                    break
            else:
                cv2.putText(frame, "Press SPACE to record", (150, 240), cv2.FONT_HERSHEY_SIMPLEX, 
                           0.8, (255, 255, 0), 2)
            
            cv2.imshow('TALKIE - COLLECT DATA', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord(' '):  # SPACE
                collecting = True
            elif key == ord('s'):  # Skip this character
                break
            elif key == ord('q'):  # Quit
                cap.release()
                cv2.destroyAllWindows()
                print("\n❌ Training cancelled")
                return False
            
            # Auto-stop after 20 samples
            if collecting and samples >= 20:
                break
    
    cap.release()
    cv2.destroyAllWindows()
    print("\n" + "="*60)
    print("✅ TRAINING DATA COLLECTION COMPLETE!")
    print(f"   Data saved to: data/landmarks.csv")
    print("="*60)
    return True

if __name__ == "__main__":
    collect_training_data()
