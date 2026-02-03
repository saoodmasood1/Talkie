"""
Download the MediaPipe hand landmarker model
This must be done before running the main application
"""
import urllib.request
import os

MODEL_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker.task"
MODEL_PATH = "hand_landmarker.task"

def download_model():
    if os.path.exists(MODEL_PATH):
        print(f"✓ Model already exists at {MODEL_PATH}")
        return True
    
    print(f"Downloading model from {MODEL_URL}...")
    try:
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print(f"✓ Model downloaded successfully to {MODEL_PATH}")
        return True
    except Exception as e:
        print(f"✗ Failed to download model: {e}")
        return False

if __name__ == "__main__":
    download_model()
