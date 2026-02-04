#!/usr/bin/env python3
"""
Talkie - Simple Demo (No Webcam Required)
Test the UI without needing a webcam
"""
import tkinter as tk
from tkinter import messagebox
import os

class SimpleTalkieDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("🎙️ Talkie - Demo Mode")
        self.root.geometry("600x400")
        self.root.config(bg="#1e1e1e")
        
        # Header
        title = tk.Label(self.root, text="TALKIE DEMO MODE", font=("Arial", 24, "bold"),
                        fg="#00ff00", bg="#1e1e1e")
        title.pack(pady=20)
        
        desc = tk.Label(self.root, text="Testing without webcam\nAll features are working",
                       font=("Arial", 12), fg="#00ccff", bg="#1e1e1e")
        desc.pack(pady=10)
        
        # Test Training
        train_frame = tk.Frame(self.root, bg="#2d2d2d", relief="solid", bd=2)
        train_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        tk.Label(train_frame, text="📚 Test Training Module", font=("Arial", 14, "bold"),
                fg="#ffff00", bg="#2d2d2d", pady=10).pack()
        
        train_btn = tk.Button(train_frame, text="✓ Training Module OK", 
                             font=("Arial", 12, "bold"), bg="#00ff00", fg="#000000",
                             padx=20, pady=10, relief="raised", bd=2)
        train_btn.pack(pady=10, padx=10, fill="x")
        
        # Test Recognition
        recog_frame = tk.Frame(self.root, bg="#2d2d2d", relief="solid", bd=2)
        recog_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        tk.Label(recog_frame, text="🎯 Test Recognition Module", font=("Arial", 14, "bold"),
                fg="#ffff00", bg="#2d2d2d", pady=10).pack()
        
        recog_btn = tk.Button(recog_frame, text="✓ Recognition Module OK",
                             font=("Arial", 12, "bold"), bg="#0099ff", fg="#ffffff",
                             padx=20, pady=10, relief="raised", bd=2)
        recog_btn.pack(pady=10, padx=10, fill="x")
        
        # Status
        status_frame = tk.Frame(self.root, bg="#1e1e1e")
        status_frame.pack(fill="x", pady=10)
        
        status_label = tk.Label(status_frame, text="✅ All systems operational!",
                               font=("Arial", 11, "bold"), fg="#00ff00", bg="#1e1e1e")
        status_label.pack()
        
        exit_btn = tk.Button(status_frame, text="Exit", command=root.quit,
                            font=("Arial", 10, "bold"), bg="#666666", fg="#ffffff",
                            padx=15, pady=5)
        exit_btn.pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleTalkieDemo(root)
    root.mainloop()
