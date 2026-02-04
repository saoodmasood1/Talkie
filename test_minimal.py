#!/usr/bin/env python3
"""
Talkie - Minimal Test
Tests if the GUI window appears
"""
import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk
import numpy as np
import time

print("Starting minimal test...")

root = tk.Tk()
root.title("Talkie - Minimal Test")
root.geometry("700x600")
root.config(bg="#1e1e1e")

print("✓ Tkinter window created")

# Title
title = tk.Label(root, text="🎙️ TEST WINDOW", font=("Arial", 20, "bold"),
                fg="#00ff00", bg="#1e1e1e")
title.pack(pady=20)
print("✓ Title added")

# Canvas for video
canvas = tk.Canvas(root, width=640, height=480, bg="#000000", relief="solid", bd=3)
canvas.pack(padx=10, pady=5)
print("✓ Canvas created")

# Create test image
test_frame = np.zeros((480, 640, 3), dtype="uint8")
cv2.putText(test_frame, "Test Image", (250, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
cv2.circle(test_frame, (320, 240), 50, (255, 0, 0), 3)

frame_rgb = cv2.cvtColor(test_frame, cv2.COLOR_BGR2RGB)
img = Image.fromarray(frame_rgb)
imgtk = ImageTk.PhotoImage(image=img)
canvas.create_image(0, 0, anchor=tk.NW, image=imgtk)
canvas.image = imgtk
print("✓ Test image displayed on canvas")

# Status
status_label = tk.Label(root, text="Window is working! Close to exit.", 
                       font=("Arial", 12), fg="#00ffff", bg="#1e1e1e")
status_label.pack(pady=10)

# Button
btn = tk.Button(root, text="Close Test", command=root.quit, 
               font=("Arial", 12, "bold"), bg="#ff0000", fg="#ffffff", padx=20, pady=10)
btn.pack(pady=10)

print("✓ All UI elements created")
print("\nWindow should appear on screen...")
print("If you see a window with a blue circle and green text, the GUI system is working!")

root.mainloop()
print("✓ Test complete")
