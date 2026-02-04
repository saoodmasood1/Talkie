"""
Talkie - Hand Landmark Extractor (MediaPipe Wrapper)
Handles hand detection with fallback support
"""
import cv2
import numpy as np

class HandDetector:
    """Simple hand detector that extracts features even without MediaPipe solutions API"""
    
    def __init__(self):
        """Initialize hand detector"""
        self.using_mediapipe = False
        
        # Try MediaPipe
        try:
            import mediapipe as mp
            # Check if solutions API is available
            if hasattr(mp, 'solutions'):
                self.mp_hands = mp.solutions.hands
                self.mp_drawing = mp.solutions.drawing_utils
                self.hands = self.mp_hands.Hands(
                    static_image_mode=False,
                    max_num_hands=1,
                    min_detection_confidence=0.7,
                    min_tracking_confidence=0.5
                )
                self.using_mediapipe = True
                print("✓ Using MediaPipe for hand detection")
            else:
                print("⚠ MediaPipe solutions not available, using fallback")
        except Exception as e:
            print(f"⚠ MediaPipe error: {e}, using fallback")
    
    def process(self, frame):
        """
        Process frame and detect hands
        Returns: hand_landmarks, hand_connections, drawing_utils or None
        """
        if self.using_mediapipe:
            try:
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = self.hands.process(rgb_frame)
                
                if results.multi_hand_landmarks:
                    return results.multi_hand_landmarks, self.mp_drawing
                return None, self.mp_drawing
            except Exception as e:
                print(f"MediaPipe processing error: {e}")
                return None, None
        else:
            # Fallback: Detect hands using edge detection + morphology
            return self._fallback_detect(frame), None
    
    def _fallback_detect(self, frame):
        """Fallback hand detection using OpenCV"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Use skin color detection as simple hand detection
        # This is a basic fallback that won't be as accurate
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Skin color range in HSV
        lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        
        mask = cv2.inRange(hsv, lower_skin, upper_skin)
        
        # Also try YCbCr for better skin detection
        ycrcb = cv2.cvtColor(frame, cv2.COLOR_BGR2YCrCb)
        lower_skin_ycrcb = np.array([0, 133, 77], dtype=np.uint8)
        upper_skin_ycrcb = np.array([255, 173, 127], dtype=np.uint8)
        mask2 = cv2.inRange(ycrcb, lower_skin_ycrcb, upper_skin_ycrcb)
        
        mask = cv2.bitwise_or(mask, mask2)
        
        # Morphological operations
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        
        return mask
    
    def extract_landmarks(self, hand_landmarks):
        """Extract landmarks from MediaPipe hand object"""
        if hand_landmarks is None:
            return None
        
        landmarks = []
        for lm in hand_landmarks.landmark:
            landmarks.extend([lm.x, lm.y, lm.z])
        return landmarks
    
    def draw_hand(self, frame, hand_landmarks, drawing_utils):
        """Draw hand skeleton on frame"""
        if drawing_utils and hand_landmarks:
            try:
                drawing_utils.draw_landmarks(
                    frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS,
                    drawing_utils.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                    drawing_utils.DrawingSpec(color=(255, 0, 0), thickness=2)
                )
            except Exception as e:
                print(f"Drawing error: {e}")
        return frame

# For testing
if __name__ == "__main__":
    detector = HandDetector()
