"""
Talkie - Training GUI
Collect hand gestures for each letter (A-Z) and digit (0-9)
"""
import tkinter as tk
from tkinter import messagebox, ttk
import cv2
from PIL import Image, ImageTk
import numpy as np
import csv
import os
from datetime import datetime
from hand_detector import HandDetector

class TrainGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Talkie - Train Model")
        self.root.geometry("900x700")
        self.root.config(bg="#1e1e1e")
        
        # MediaPipe with fallback
        try:
            self.detector = HandDetector()
        except Exception as e:
            messagebox.showerror("Error", f"Could not initialize hand detector: {e}")
            root.destroy()
            return
        
        # Training data
        self.characters = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ') + list('0123456789')
        self.current_char_idx = 0
        self.samples_per_char = 20
        self.sample_count = 0
        self.collecting = False
        
        # CSV file for training data
        self.csv_file = 'data/landmarks.csv'
        os.makedirs('data', exist_ok=True)
        
        # Video capture
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup tkinter UI"""
        # Title
        title = tk.Label(self.root, text="🎙️ Talkie Training", font=("Arial", 24, "bold"), 
                        fg="#00ff00", bg="#1e1e1e")
        title.pack(pady=10)
        
        # Info panel
        info_frame = tk.Frame(self.root, bg="#2d2d2d", relief="sunken", bd=2)
        info_frame.pack(fill="x", padx=10, pady=5)
        
        self.char_label = tk.Label(info_frame, text="Character: A", font=("Arial", 16, "bold"),
                                   fg="#00ff00", bg="#2d2d2d")
        self.char_label.pack(side="left", padx=20, pady=10)
        
        self.sample_label = tk.Label(info_frame, text="Samples: 0/20", font=("Arial", 14),
                                     fg="#ffff00", bg="#2d2d2d")
        self.sample_label.pack(side="left", padx=20, pady=10)
        
        self.progress_label = tk.Label(info_frame, text="Progress: A (1/36)", font=("Arial", 12),
                                       fg="#00ccff", bg="#2d2d2d")
        self.progress_label.pack(side="left", padx=20, pady=10)
        
        # Video canvas
        self.canvas = tk.Canvas(self.root, width=640, height=480, bg="#000000", relief="solid", bd=3)
        self.canvas.pack(padx=10, pady=5)
        
        # Status bar - LARGE AND VISIBLE
        self.status_var = tk.StringVar(value="🎬 Ready to collect gestures - Click START COLLECTION")
        status_bar = tk.Label(self.root, textvariable=self.status_var, font=("Arial", 12, "bold"),
                             fg="#ffff00", bg="#2d2d2d", relief="sunken", pady=10)
        status_bar.pack(fill="x", padx=10, pady=5)
        
        # Button frame - BIG BUTTONS
        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(pady=10)
        
        self.start_btn = tk.Button(btn_frame, text="▶ START COLLECTION", command=self.start_collection,
                                   font=("Arial", 14, "bold"), bg="#00ff00", fg="#000000", 
                                   padx=20, pady=12, relief="raised", bd=3, activebackground="#00dd00")
        self.start_btn.pack(side="left", padx=8)
        
        self.stop_btn = tk.Button(btn_frame, text="⏹ STOP", command=self.stop_collection,
                                  font=("Arial", 14, "bold"), bg="#ff0000", fg="#ffffff",
                                  padx=20, pady=12, relief="raised", bd=3, state="disabled", 
                                  activebackground="#dd0000")
        self.stop_btn.pack(side="left", padx=8)
        
        self.next_btn = tk.Button(btn_frame, text="⏭ NEXT CHAR", command=self.next_character,
                                  font=("Arial", 14, "bold"), bg="#0099ff", fg="#ffffff",
                                  padx=20, pady=12, relief="raised", bd=3, activebackground="#0077dd")
        self.next_btn.pack(side="left", padx=8)
        
        exit_btn = tk.Button(btn_frame, text="❌ EXIT", command=self.exit_app,
                            font=("Arial", 14, "bold"), bg="#666666", fg="#ffffff",
                            padx=20, pady=12, relief="raised", bd=3, activebackground="#555555")
        exit_btn.pack(side="left", padx=8)
        
        # Start video loop
        self.update_video()
        
    def update_video(self):
        """Capture and display video"""
        ret, frame = self.cap.read()
        if not ret:
            self.root.after(10, self.update_video)
            return
        
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Detect hands
        hand_landmarks, drawing_utils = self.detector.process(frame)
        
        # Draw hands
        if hand_landmarks is not None and len(hand_landmarks) > 0:
            if drawing_utils:
                for landmarks in hand_landmarks:
                    frame = self.detector.draw_hand(frame, landmarks, drawing_utils)
                    
                    # Collect data if active
                    if self.collecting:
                        hand_data = self.detector.extract_landmarks(landmarks)
                        if hand_data:
                            self.save_landmarks(hand_data)
                            self.sample_count += 1
                            self.sample_label.config(text=f"Samples: {self.sample_count}/{self.samples_per_char}")
                            self.status_var.set(f"✓ Collected sample {self.sample_count}")
                            
                            if self.sample_count >= self.samples_per_char:
                                self.status_var.set(f"✓ Completed {self.characters[self.current_char_idx]}! Moving to next...")
                                self.collecting = False
                                self.start_btn.config(state="normal")
                                self.stop_btn.config(state="disabled")
        
        # Add status text on frame
        char = self.characters[self.current_char_idx]
        status_text = f"Character: {char} | Samples: {self.sample_count}/{self.samples_per_char}"
        cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                   0.7, (0, 255, 0), 2)
        
        if self.collecting:
            cv2.putText(frame, "● RECORDING - SHOW YOUR GESTURE!", (200, 30), cv2.FONT_HERSHEY_SIMPLEX,
                       0.8, (0, 0, 255), 3)
        
        # Draw sample collection indicator - LARGE CIRCLES
        circle_radius = 25
        circles_per_row = 10
        start_x = 20
        start_y = 480 - 70
        
        try:
            for i in range(self.samples_per_char):
                col = i % circles_per_row
                row = i // circles_per_row
                x = start_x + (col * (circle_radius * 2 + 10))
                y = start_y + (row * (circle_radius * 2 + 10))
                
                # Skip if out of bounds
                if x < 0 or x > 640 or y < 0 or y > 480:
                    continue
                
                if i < self.sample_count:
                    # Green filled circle = collected
                    cv2.circle(frame, (x, y), circle_radius, (0, 255, 0), -1)
                    cv2.putText(frame, str(i+1), (x-8, y+8), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
                else:
                    # Gray empty circle = not collected
                    cv2.circle(frame, (x, y), circle_radius, (100, 100, 100), 2)
        except Exception as e:
            pass
        
        # Convert to PIL and display
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        imgtk = ImageTk.PhotoImage(image=img)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=imgtk)
        self.canvas.image = imgtk
        
        self.root.after(10, self.update_video)
    
    def extract_landmarks(self, hand_landmarks):
        """Extract hand landmarks as features"""
        landmarks = []
        for lm in hand_landmarks.landmark:
            landmarks.extend([lm.x, lm.y, lm.z])
        return landmarks
    
    def save_landmarks(self, landmarks):
        """Save landmarks to CSV"""
        char = self.characters[self.current_char_idx]
        row = landmarks + [char]
        
        file_exists = os.path.exists(self.csv_file)
        with open(self.csv_file, 'a', newline='') as f:
            writer = csv.writer(f)
            if not file_exists:
                # Write header
                header = [f'x{i}' for i in range(21)] + [f'y{i}' for i in range(21)] + \
                        [f'z{i}' for i in range(21)] + ['label']
                writer.writerow(header)
            writer.writerow(row)
    
    def start_collection(self):
        """Start collecting samples for current character"""
        self.collecting = True
        self.sample_count = 0
        self.sample_label.config(text=f"Samples: 0/{self.samples_per_char}")
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        char = self.characters[self.current_char_idx]
        self.status_var.set(f"🔴 RECORDING '{char}' - Show hand gesture clearly to camera! (Need {self.samples_per_char} samples)")
    
    def stop_collection(self):
        """Stop collection"""
        self.collecting = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.status_var.set(f"⏸ Paused. Collected {self.sample_count}/{self.samples_per_char} samples. Click NEXT CHAR to continue.")
    
    def next_character(self):
        """Move to next character"""
        self.collecting = False
        self.sample_count = 0
        
        if self.current_char_idx < len(self.characters) - 1:
            self.current_char_idx += 1
            char = self.characters[self.current_char_idx]
            self.char_label.config(text=f"Character: {char}")
            self.sample_label.config(text="Samples: 0/20")
            progress = f"{char} ({self.current_char_idx + 1}/{len(self.characters)})"
            self.progress_label.config(text=f"Progress: {progress}")
            self.status_var.set(f"Ready for '{char}'. Click 'Start Collection'!")
            self.start_btn.config(state="normal")
            self.stop_btn.config(state="disabled")
        else:
            messagebox.showinfo("Training Complete", 
                              f"✓ Completed all {len(self.characters)} characters!\n"
                              f"Training data saved to: {self.csv_file}")
            self.current_char_idx = 0
            char = self.characters[self.current_char_idx]
            self.char_label.config(text=f"Character: {char}")
            self.progress_label.config(text=f"Progress: {char} (1/{len(self.characters)})")
            self.status_var.set("Training cycle complete! Ready for new cycle.")
    
    def exit_app(self):
        """Exit application"""
        self.cap.release()
        cv2.destroyAllWindows()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainGUI(root)
    root.mainloop()
