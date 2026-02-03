"""
TALKIE ANALYTICS & STATISTICS MODULE
Comprehensive data analysis and performance tracking
"""

import pandas as pd
import numpy as np
import os
import json
from datetime import datetime
from typing import Dict, List, Tuple
from collections import defaultdict, Counter

class Analytics:
    """Analytics and statistics tracking for Talkie"""
    
    def __init__(self, stats_file='talkie_stats.json'):
        self.stats_file = stats_file
        self.stats = self.load_stats()
    
    def load_stats(self) -> Dict:
        """Load statistics from file"""
        if os.path.exists(self.stats_file):
            try:
                with open(self.stats_file, 'r') as f:
                    return json.load(f)
            except:
                return self._init_stats()
        return self._init_stats()
    
    def _init_stats(self) -> Dict:
        """Initialize statistics structure"""
        return {
            'session_count': 0,
            'total_samples_collected': 0,
            'gesture_stats': {},
            'model_training': [],
            'recognition_sessions': [],
            'performance_metrics': [],
            'creation_date': datetime.now().isoformat()
        }
    
    def save_stats(self):
        """Save statistics to file"""
        try:
            with open(self.stats_file, 'w') as f:
                json.dump(self.stats, f, indent=2)
        except Exception as e:
            print(f"Error saving stats: {e}")
    
    def record_data_collection(self, gesture_name: str, num_samples: int):
        """Record gesture data collection"""
        if gesture_name not in self.stats['gesture_stats']:
            self.stats['gesture_stats'][gesture_name] = {
                'total_samples': 0,
                'collection_count': 0,
                'last_collected': None
            }
        
        self.stats['gesture_stats'][gesture_name]['total_samples'] += num_samples
        self.stats['gesture_stats'][gesture_name]['collection_count'] += 1
        self.stats['gesture_stats'][gesture_name]['last_collected'] = datetime.now().isoformat()
        self.stats['total_samples_collected'] += num_samples
        self.save_stats()
    
    def record_training(self, model_name: str, accuracy: float, metrics: Dict):
        """Record model training session"""
        training_record = {
            'timestamp': datetime.now().isoformat(),
            'model_name': model_name,
            'accuracy': accuracy,
            'precision': metrics.get('precision', 0),
            'recall': metrics.get('recall', 0),
            'f1': metrics.get('f1', 0),
            'train_time': metrics.get('train_time', 0)
        }
        self.stats['model_training'].append(training_record)
        self.save_stats()
    
    def record_recognition_session(self, session_data: Dict):
        """Record recognition session"""
        session_record = {
            'timestamp': datetime.now().isoformat(),
            'duration_seconds': session_data.get('duration', 0),
            'predictions_made': session_data.get('predictions', 0),
            'unique_gestures': session_data.get('unique_gestures', 0),
            'average_confidence': session_data.get('avg_confidence', 0)
        }
        self.stats['recognition_sessions'].append(session_record)
        self.save_stats()
    
    def get_gesture_stats(self) -> Dict:
        """Get gesture collection statistics"""
        return self.stats['gesture_stats']
    
    def get_model_stats(self) -> List:
        """Get model training statistics"""
        return self.stats['model_training']
    
    def get_best_model(self) -> Dict:
        """Get best performing model"""
        if not self.stats['model_training']:
            return {}
        return max(self.stats['model_training'], key=lambda x: x['accuracy'])
    
    def get_average_accuracy(self) -> float:
        """Get average training accuracy"""
        if not self.stats['model_training']:
            return 0.0
        return np.mean([m['accuracy'] for m in self.stats['model_training']])
    
    def get_total_training_time(self) -> float:
        """Get total training time across all sessions"""
        return sum(m['train_time'] for m in self.stats['model_training'])
    
    def generate_summary(self) -> str:
        """Generate statistics summary"""
        gesture_stats = self.get_gesture_stats()
        model_stats = self.get_model_stats()
        
        summary = "\n" + "="*60 + "\n"
        summary += "📊 TALKIE STATISTICS SUMMARY\n"
        summary += "="*60 + "\n\n"
        
        # Data Collection Stats
        summary += "📷 DATA COLLECTION:\n"
        summary += f"  Total Samples: {self.stats['total_samples_collected']}\n"
        summary += f"  Gesture Classes: {len(gesture_stats)}\n"
        if gesture_stats:
            summary += "  \n  Gestures:\n"
            for gesture, stats in gesture_stats.items():
                summary += f"    • {gesture}: {stats['total_samples']} samples ({stats['collection_count']} collections)\n"
        
        # Training Stats
        summary += f"\n🧠 MODEL TRAINING:\n"
        summary += f"  Total Training Sessions: {len(model_stats)}\n"
        if model_stats:
            best_model = self.get_best_model()
            summary += f"  Best Model: {best_model['model_name']} ({best_model['accuracy']:.2%})\n"
            summary += f"  Average Accuracy: {self.get_average_accuracy():.2%}\n"
            summary += f"  Total Training Time: {self.get_total_training_time():.1f}s\n"
        
        # Recognition Stats
        recognition_sessions = self.stats['recognition_sessions']
        summary += f"\n🎤 RECOGNITION SESSIONS:\n"
        summary += f"  Total Sessions: {len(recognition_sessions)}\n"
        if recognition_sessions:
            total_duration = sum(s['duration_seconds'] for s in recognition_sessions)
            total_predictions = sum(s['predictions_made'] for s in recognition_sessions)
            avg_confidence = np.mean([s['average_confidence'] for s in recognition_sessions])
            summary += f"  Total Duration: {total_duration:.1f}s\n"
            summary += f"  Total Predictions: {total_predictions}\n"
            summary += f"  Average Confidence: {avg_confidence:.2%}\n"
        
        summary += "\n" + "="*60 + "\n"
        return summary


class PerformanceMonitor:
    """Monitor real-time performance metrics"""
    
    def __init__(self):
        self.fps_history = []
        self.latency_history = []
        self.confidence_history = []
        self.current_fps = 0
        self.current_latency = 0
        self.current_confidence = 0
    
    def record_frame(self, fps: float, latency: float, confidence: float):
        """Record frame performance"""
        self.fps_history.append(fps)
        self.latency_history.append(latency)
        self.confidence_history.append(confidence)
        
        self.current_fps = fps
        self.current_latency = latency
        self.current_confidence = confidence
        
        # Keep only last 100 frames
        if len(self.fps_history) > 100:
            self.fps_history.pop(0)
            self.latency_history.pop(0)
            self.confidence_history.pop(0)
    
    def get_average_fps(self) -> float:
        """Get average FPS"""
        return np.mean(self.fps_history) if self.fps_history else 0
    
    def get_average_latency(self) -> float:
        """Get average latency in ms"""
        return np.mean(self.latency_history) if self.latency_history else 0
    
    def get_average_confidence(self) -> float:
        """Get average confidence"""
        return np.mean(self.confidence_history) if self.confidence_history else 0
    
    def get_stats(self) -> Dict:
        """Get all performance stats"""
        return {
            'current_fps': self.current_fps,
            'average_fps': self.get_average_fps(),
            'current_latency_ms': self.current_latency * 1000,
            'average_latency_ms': self.get_average_latency() * 1000,
            'current_confidence': self.current_confidence,
            'average_confidence': self.get_average_confidence(),
            'frames_recorded': len(self.fps_history)
        }


class DataAnalyzer:
    """Analyze collected landmark data"""
    
    @staticmethod
    def analyze_dataset(data_path='data/landmarks.csv') -> Dict:
        """Analyze dataset statistics"""
        try:
            df = pd.read_csv(data_path, header=None)
            
            stats = {
                'total_samples': len(df),
                'total_features': len(df.columns) - 1,  # Exclude label
                'unique_classes': df.iloc[:, -1].nunique(),
                'class_distribution': df.iloc[:, -1].value_counts().to_dict(),
                'feature_stats': {
                    'min': float(df.iloc[:, :-1].min().min()),
                    'max': float(df.iloc[:, :-1].max().max()),
                    'mean': float(df.iloc[:, :-1].mean().mean()),
                    'std': float(df.iloc[:, :-1].std().mean())
                },
                'imbalance_ratio': float(df.iloc[:, -1].value_counts().max() / df.iloc[:, -1].value_counts().min())
            }
            
            return stats
        except Exception as e:
            print(f"Error analyzing dataset: {e}")
            return {}
    
    @staticmethod
    def find_outliers(data_path='data/landmarks.csv', threshold=3.0) -> List[int]:
        """Find outlier samples using z-score"""
        try:
            df = pd.read_csv(data_path, header=None)
            features = df.iloc[:, :-1]
            
            z_scores = np.abs((features - features.mean()) / features.std())
            outliers = (z_scores > threshold).any(axis=1)
            
            return list(df[outliers].index)
        except Exception as e:
            print(f"Error finding outliers: {e}")
            return []


# Global instances
analytics = Analytics()
performance_monitor = PerformanceMonitor()
data_analyzer = DataAnalyzer()

if __name__ == "__main__":
    print(analytics.generate_summary())
