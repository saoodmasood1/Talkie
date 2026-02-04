"""
Talkie - Main Launcher
Simple 2-option interface: Train Model or Start Talkie
"""
import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys

class TalkieLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("🎙️ Talkie")
        self.root.geometry("600x500")
        self.root.config(bg="#1e1e1e")
        self.root.resizable(False, False)
        
        # Center on screen
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup main launcher UI"""
        # Header
        header = tk.Frame(self.root, bg="#1e1e1e")
        header.pack(fill="x", pady=20)
        
        title = tk.Label(header, text="🎙️", font=("Arial", 60), fg="#00ff00", bg="#1e1e1e")
        title.pack()
        
        subtitle = tk.Label(header, text="TALKIE", font=("Arial", 32, "bold"), 
                           fg="#00ff00", bg="#1e1e1e")
        subtitle.pack()
        
        desc = tk.Label(header, text="Hand Gesture Recognition for Sign Language", 
                       font=("Arial", 12), fg="#00ccff", bg="#1e1e1e")
        desc.pack()
        
        # Separator
        sep = tk.Frame(self.root, height=2, bg="#00ff00")
        sep.pack(fill="x", padx=40, pady=10)
        
        # Main content
        content = tk.Frame(self.root, bg="#1e1e1e")
        content.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Train button
        train_frame = tk.Frame(content, bg="#2d2d2d", relief="solid", bd=2)
        train_frame.pack(fill="both", expand=True, pady=10)
        
        train_label = tk.Label(train_frame, text="📚 TRAIN MODEL", font=("Arial", 16, "bold"),
                              fg="#ffff00", bg="#2d2d2d", pady=10)
        train_label.pack()
        
        train_desc = tk.Label(train_frame, text="Teach Talkie the alphabet (A-Z) and digits (0-9)\nby showing hand gestures to the camera",
                             font=("Arial", 11), fg="#cccccc", bg="#2d2d2d", pady=10)
        train_desc.pack()
        
        train_btn = tk.Button(train_frame, text="▶ Start Training", command=self.start_training,
                             font=("Arial", 14, "bold"), bg="#00ff00", fg="#000000",
                             padx=20, pady=12, relief="raised", bd=3)
        train_btn.pack(pady=10, padx=20, fill="x")
        
        # Recognize button
        recognize_frame = tk.Frame(content, bg="#2d2d2d", relief="solid", bd=2)
        recognize_frame.pack(fill="both", expand=True, pady=10)
        
        recognize_label = tk.Label(recognize_frame, text="🎯 START TALKIE", font=("Arial", 16, "bold"),
                                  fg="#00ff00", bg="#2d2d2d", pady=10)
        recognize_label.pack()
        
        recognize_desc = tk.Label(recognize_frame, text="Use trained model to recognize hand gestures\nand build words from recognized letters",
                                 font=("Arial", 11), fg="#cccccc", bg="#2d2d2d", pady=10)
        recognize_desc.pack()
        
        recognize_btn = tk.Button(recognize_frame, text="▶ Start Recognition", command=self.start_recognition,
                                 font=("Arial", 14, "bold"), bg="#0099ff", fg="#ffffff",
                                 padx=20, pady=12, relief="raised", bd=3)
        recognize_btn.pack(pady=10, padx=20, fill="x")
        
        # Footer
        footer = tk.Frame(self.root, bg="#1e1e1e")
        footer.pack(fill="x", pady=10)
        
        exit_btn = tk.Button(footer, text="❌ Exit", command=self.root.quit,
                            font=("Arial", 11, "bold"), bg="#666666", fg="#ffffff",
                            padx=15, pady=8)
        exit_btn.pack()
        
        info = tk.Label(footer, text="Version 1.0 | Simple & Focused", 
                       font=("Arial", 9), fg="#888888", bg="#1e1e1e")
        info.pack(pady=5)
    
    def start_training(self):
        """Launch training GUI"""
        try:
            subprocess.Popen([sys.executable, "train_gui.py"], 
                           cwd=os.path.dirname(os.path.abspath(__file__)))
        except Exception as e:
            messagebox.showerror("Error", f"Could not start training: {e}")
    
    def start_recognition(self):
        """Launch recognition GUI"""
        # Check if model exists
        if not os.path.exists('models/talkie_model.p'):
            messagebox.showerror("Model Not Found", 
                               "Please train the model first by clicking 'Start Training'")
            return
        
        try:
            subprocess.Popen([sys.executable, "recognize_gui.py"],
                           cwd=os.path.dirname(os.path.abspath(__file__)))
        except Exception as e:
            messagebox.showerror("Error", f"Could not start recognition: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TalkieLauncher(root)
    root.mainloop()
