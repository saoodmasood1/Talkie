"""
Talkie - Recognition GUI
Real-time hand gesture recognition with letter display and hand pointer
"""
import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk
import numpy as np
import pickle
import os
from sklearn.preprocessing import StandardScaler
from hand_detector import HandDetector

class RecognizeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Talkie - Recognize Gestures")
        self.root.geometry("1000x750")
        self.root.config(bg="#1e1e1e")
        
        # Check if model exists
        if not os.path.exists('models/talkie_model.p'):
            messagebox.showerror("Error", "Model not found! Please train the model first.")
            root.destroy()
            return
        
        # Load model
        with open('models/talkie_model.p', 'rb') as f:
            self.model_data = pickle.load(f)
            self.model = self.model_data['model']
            self.scaler = self.model_data.get('scaler', StandardScaler())
        
        # MediaPipe with fallback
        try:
            self.detector = HandDetector()
        except Exception as e:
            messagebox.showerror("Error", f"Could not initialize hand detector: {e}")
            root.destroy()
            return
        
        # Recognition state
        self.predicted_char = ""
        self.confidence = 0
        self.word = ""
        self.buffer_frames = []
        self.buffer_size = 5
        
        # Video capture
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup tkinter UI"""
        # Title
        title = tk.Label(self.root, text="🎙️ Talkie - Gesture Recognition", 
                        font=("Arial", 24, "bold"), fg="#00ff00", bg="#1e1e1e")
        title.pack(pady=10)
        
        # Video canvas
        self.canvas = tk.Canvas(self.root, width=640, height=480, bg="#000000", relief="solid", bd=2)
        self.canvas.pack(padx=10, pady=5)
        
        # Recognition display frame
        display_frame = tk.Frame(self.root, bg="#2d2d2d", relief="sunken", bd=2)
        display_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Label(display_frame, text="Detected Letter:", font=("Arial", 12),
                fg="#00ccff", bg="#2d2d2d").pack(side="left", padx=10, pady=5)
        
        self.letter_display = tk.Label(display_frame, text="?", font=("Arial", 48, "bold"),
                                       fg="#00ff00", bg="#2d2d2d", width=3)
        self.letter_display.pack(side="left", padx=10)
        
        tk.Label(display_frame, text="Confidence:", font=("Arial", 12),
                fg="#ffff00", bg="#2d2d2d").pack(side="left", padx=10)
        
        self.confidence_display = tk.Label(display_frame, text="0%", font=("Arial", 14, "bold"),
                                          fg="#ff6600", bg="#2d2d2d")
        self.confidence_display.pack(side="left", padx=5)
        
        # Word builder frame
        word_frame = tk.Frame(self.root, bg="#2d2d2d", relief="sunken", bd=2)
        word_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Label(word_frame, text="Word:", font=("Arial", 12, "bold"),
                fg="#00ff00", bg="#2d2d2d").pack(side="left", padx=10, pady=5)
        
        self.word_display = tk.Label(word_frame, text="", font=("Arial", 16, "bold"),
                                    fg="#ffff00", bg="#2d2d2d", width=30, justify="left")
        self.word_display.pack(side="left", padx=10, fill="x", expand=True)
        
        # Instructions and buttons frame
        instr_frame = tk.Frame(self.root, bg="#1e1e1e")
        instr_frame.pack(pady=5)
        
        tk.Label(instr_frame, text="Press: [SPACE] = Add Letter | [BACKSPACE] = Delete | [ENTER] = Add Space", 
                font=("Arial", 10), fg="#00ccff", bg="#1e1e1e").pack()
        
        # Button frame
        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(pady=10)
        
        add_btn = tk.Button(btn_frame, text="➕ Add Letter", command=self.add_letter,
                           font=("Arial", 11, "bold"), bg="#00ff00", fg="#000000", padx=10, pady=5)
        add_btn.pack(side="left", padx=5)
        
        space_btn = tk.Button(btn_frame, text="␣ Add Space", command=self.add_space,
                             font=("Arial", 11, "bold"), bg="#0099ff", fg="#ffffff", padx=10, pady=5)
        space_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(btn_frame, text="⌫ Delete", command=self.delete_char,
                              font=("Arial", 11, "bold"), bg="#ff6600", fg="#ffffff", padx=10, pady=5)
        delete_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(btn_frame, text="🗑 Clear All", command=self.clear_word,
                             font=("Arial", 11, "bold"), bg="#ff0000", fg="#ffffff", padx=10, pady=5)
        clear_btn.pack(side="left", padx=5)
        
        speak_btn = tk.Button(btn_frame, text="🔊 Speak", command=self.speak_word,
                             font=("Arial", 11, "bold"), bg="#9900ff", fg="#ffffff", padx=10, pady=5)
        speak_btn.pack(side="left", padx=5)
        
        exit_btn = tk.Button(btn_frame, text="❌ Exit", command=self.exit_app,
                            font=("Arial", 11, "bold"), bg="#666666", fg="#ffffff", padx=10, pady=5)
        exit_btn.pack(side="left", padx=5)
        
        # Bind keyboard
        self.root.bind('<space>', lambda e: self.add_letter())
        self.root.bind('<BackSpace>', lambda e: self.delete_char())
        self.root.bind('<Return>', lambda e: self.add_space())
        
        # Start video loop
        self.update_video()
        
    def update_video(self):
        """Capture and process video"""
        ret, frame = self.cap.read()
        if not ret:
            self.root.after(10, self.update_video)
            return
        
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Detect hands
        hand_landmarks, drawing_utils = self.detector.process(frame)
        
        # Draw hands and predict
        if hand_landmarks is not None and len(hand_landmarks) > 0:
            if drawing_utils:
                for landmarks in hand_landmarks:
                    frame = self.detector.draw_hand(frame, landmarks, drawing_utils)
                    
                    # Draw hand pointer (index finger tip)
                    if hasattr(landmarks, 'landmark'):
                        index_tip = landmarks.landmark[8]
                        pointer_x = int(index_tip.x * w)
                        pointer_y = int(index_tip.y * h)
                        cv2.circle(frame, (pointer_x, pointer_y), 15, (0, 255, 255), 3)
                        cv2.circle(frame, (pointer_x, pointer_y), 8, (255, 0, 255), -1)
                    
                    # Predict gesture
                    hand_data = self.detector.extract_landmarks(landmarks)
                    if hand_data:
                        landmarks_scaled = self.scaler.transform([hand_data])
                        
                        prediction = self.model.predict(landmarks_scaled)[0]
                        confidence = max(self.model.predict_proba(landmarks_scaled)[0]) * 100
                        
                        self.predicted_char = prediction
                        self.confidence = confidence
                        
                        self.letter_display.config(text=prediction)
                        self.confidence_display.config(text=f"{confidence:.1f}%")
                        
                        # Add confidence bar on video
                        cv2.putText(frame, f"Detected: {prediction} ({confidence:.0f}%)", 
                                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            self.letter_display.config(text="?")
            self.confidence_display.config(text="0%")
            cv2.putText(frame, "Show your hand gesture...", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 165, 255), 2)
        
        # Display current word
        cv2.putText(frame, f"Word: {self.word}", (10, 460), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        
        # Convert and display
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        imgtk = ImageTk.PhotoImage(image=img)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=imgtk)
        self.canvas.image = imgtk
        
        self.root.after(10, self.update_video)
    
    def extract_landmarks(self, hand_landmarks):
        """Extract hand landmarks"""
        landmarks = []
        for lm in hand_landmarks.landmark:
            landmarks.extend([lm.x, lm.y, lm.z])
        return landmarks
    
    def add_letter(self):
        """Add detected letter to word"""
        if self.predicted_char and self.confidence > 60:
            self.word += self.predicted_char
            self.word_display.config(text=self.word)
        else:
            messagebox.showwarning("Low Confidence", "Confidence too low! Show clearer gesture.")
    
    def add_space(self):
        """Add space to word"""
        if self.word:
            self.word += " "
            self.word_display.config(text=self.word)
    
    def delete_char(self):
        """Delete last character"""
        if self.word:
            self.word = self.word[:-1]
            self.word_display.config(text=self.word)
    
    def clear_word(self):
        """Clear entire word"""
        self.word = ""
        self.word_display.config(text=self.word)
    
    def speak_word(self):
        """Speak the word"""
        if self.word.strip():
            try:
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(self.word)
                engine.runAndWait()
            except Exception as e:
                messagebox.showerror("Error", f"Could not speak: {e}")
        else:
            messagebox.showwarning("Empty Word", "No word to speak!")
    
    def exit_app(self):
        """Exit application"""
        self.cap.release()
        cv2.destroyAllWindows()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = RecognizeGUI(root)
    root.mainloop()
