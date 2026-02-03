"""
TALKIE GESTURE SEQUENCE RECOGNITION
Recognize sequences and combinations of gestures
"""

from typing import List, Dict, Tuple
from collections import deque
import time

class GestureSequence:
    """Define a gesture sequence"""
    
    def __init__(self, name: str, gestures: List[str], time_window: float = 3.0):
        """
        Initialize gesture sequence
        
        Args:
            name: Sequence name (e.g., "HELLO_THANKS")
            gestures: List of gestures in order
            time_window: Max time between gestures (seconds)
        """
        self.name = name
        self.gestures = gestures
        self.time_window = time_window
    
    def __repr__(self) -> str:
        return f"GestureSequence({self.name}: {' → '.join(self.gestures)})"


class SequenceRecognizer:
    """Recognize gesture sequences"""
    
    def __init__(self, max_history: int = 10):
        """
        Initialize sequence recognizer
        
        Args:
            max_history: Max number of gestures to track
        """
        self.gesture_history = deque(maxlen=max_history)
        self.time_history = deque(maxlen=max_history)
        self.sequences: Dict[str, GestureSequence] = {}
        self.last_gesture = None
        self.last_time = None
    
    def register_sequence(self, sequence: GestureSequence):
        """Register a gesture sequence"""
        self.sequences[sequence.name] = sequence
    
    def register_sequences(self, sequences: List[GestureSequence]):
        """Register multiple gesture sequences"""
        for seq in sequences:
            self.register_sequence(seq)
    
    def add_gesture(self, gesture: str, confidence: float = 1.0):
        """Add gesture to history"""
        current_time = time.time()
        
        # Clear history if too much time has passed
        if self.last_time and (current_time - self.last_time) > 5.0:
            self.gesture_history.clear()
            self.time_history.clear()
        
        self.gesture_history.append((gesture, confidence))
        self.time_history.append(current_time)
        self.last_gesture = gesture
        self.last_time = current_time
    
    def check_sequences(self) -> Tuple[str, float]:
        """
        Check if any registered sequence matches history
        
        Returns:
            Tuple of (sequence_name, confidence) or (None, 0.0)
        """
        if len(self.gesture_history) < 2:
            return None, 0.0
        
        best_match = None
        best_confidence = 0.0
        
        for seq_name, sequence in self.sequences.items():
            match_confidence = self._match_sequence(sequence)
            if match_confidence > best_confidence:
                best_match = seq_name
                best_confidence = match_confidence
        
        return best_match, best_confidence
    
    def _match_sequence(self, sequence: GestureSequence) -> float:
        """
        Check if sequence matches recent history
        
        Returns:
            Confidence score (0.0 to 1.0)
        """
        history_gestures = [g[0] for g in self.gesture_history]
        history_confidences = [g[1] for g in self.gesture_history]
        
        seq_len = len(sequence.gestures)
        
        # Check for exact match at end of history
        if len(history_gestures) >= seq_len:
            recent_gestures = history_gestures[-seq_len:]
            recent_times = list(self.time_history)[-seq_len:]
            
            # Check gesture sequence
            if recent_gestures == sequence.gestures:
                # Check time constraints
                if self._check_timing(recent_times, sequence.time_window):
                    # Calculate confidence as average gesture confidence
                    recent_confidences = history_confidences[-seq_len:]
                    return sum(recent_confidences) / len(recent_confidences)
        
        return 0.0
    
    def _check_timing(self, times: List[float], time_window: float) -> bool:
        """Check if gestures are within time window"""
        if not times:
            return False
        
        total_time = times[-1] - times[0]
        return total_time <= time_window
    
    def get_history(self) -> List[Tuple[str, float]]:
        """Get gesture history"""
        return list(self.gesture_history)
    
    def clear_history(self):
        """Clear gesture history"""
        self.gesture_history.clear()
        self.time_history.clear()
    
    def get_statistics(self) -> Dict:
        """Get sequence recognition statistics"""
        return {
            'history_size': len(self.gesture_history),
            'registered_sequences': len(self.sequences),
            'last_gesture': self.last_gesture,
            'gestures_in_sequence': list(self.gesture_history),
            'available_sequences': list(self.sequences.keys())
        }


class GestureSequenceBuilder:
    """Builder for creating gesture sequences"""
    
    def __init__(self):
        self.sequences: List[GestureSequence] = []
    
    def add_sequence(self, name: str, gestures: List[str], time_window: float = 3.0):
        """Add a new sequence"""
        sequence = GestureSequence(name, gestures, time_window)
        self.sequences.append(sequence)
        return self
    
    def build(self) -> List[GestureSequence]:
        """Build and return sequences"""
        return self.sequences


# Pre-defined sequence examples
DEFAULT_SEQUENCES = [
    GestureSequence("HELLO_GOODBYE", ["HELLO", "GOODBYE"], time_window=2.0),
    GestureSequence("THANKS_PLEASE", ["THANKS", "PLEASE"], time_window=2.0),
    GestureSequence("YES_NO", ["YES", "YES"], time_window=2.0),  # Double YES
    GestureSequence("QUESTION", ["PLEASE", "THANKS", "PLEASE"], time_window=3.0),  # Question pattern
]

if __name__ == "__main__":
    # Example usage
    recognizer = SequenceRecognizer()
    recognizer.register_sequences(DEFAULT_SEQUENCES)
    
    # Simulate gesture sequence
    recognizer.add_gesture("HELLO", 0.95)
    time.sleep(0.5)
    recognizer.add_gesture("GOODBYE", 0.92)
    
    seq_name, confidence = recognizer.check_sequences()
    print(f"Detected: {seq_name} (confidence: {confidence:.2%})")
