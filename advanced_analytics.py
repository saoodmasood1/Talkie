"""
TALKIE ADVANCED ANALYTICS
Real-time performance monitoring and statistics
"""
import json
import os
from datetime import datetime
from collections import defaultdict
import pandas as pd
import numpy as np

class Analytics:
    """Advanced analytics and statistics tracking"""
    
    def __init__(self, log_file='analytics.json'):
        self.log_file = log_file
        self.data = self._load_data()
    
    def _load_data(self):
        """Load analytics data from file"""
        if os.path.exists(self.log_file):
            try:
                with open(self.log_file, 'r') as f:
                    return json.load(f)
            except:
                return self._init_data()
        return self._init_data()
    
    def _init_data(self):
        """Initialize analytics data structure"""
        return {
            'sessions': [],
            'gestures': defaultdict(dict),
            'models': [],
            'performance': []
        }
    
    def _save_data(self):
        """Save analytics data to file"""
        with open(self.log_file, 'w') as f:
            json.dump(self.data, f, indent=2, default=str)
    
    def log_session(self, session_type, duration, status):
        """Log a session"""
        session = {
            'timestamp': datetime.now().isoformat(),
            'type': session_type,
            'duration': duration,
            'status': status
        }
        self.data['sessions'].append(session)
        self._save_data()
    
    def log_gesture_prediction(self, gesture, confidence, correct):
        """Log gesture prediction"""
        if gesture not in self.data['gestures']:
            self.data['gestures'][gesture] = {
                'total': 0,
                'correct': 0,
                'confidences': []
            }
        
        self.data['gestures'][gesture]['total'] += 1
        if correct:
            self.data['gestures'][gesture]['correct'] += 1
        self.data['gestures'][gesture]['confidences'].append(confidence)
        self._save_data()
    
    def log_model_training(self, accuracy, num_gestures, training_time):
        """Log model training session"""
        model = {
            'timestamp': datetime.now().isoformat(),
            'accuracy': accuracy,
            'gestures': num_gestures,
            'training_time': training_time
        }
        self.data['models'].append(model)
        self._save_data()
    
    def get_gesture_accuracy(self, gesture):
        """Get accuracy for a specific gesture"""
        if gesture not in self.data['gestures']:
            return 0.0
        
        total = self.data['gestures'][gesture]['total']
        if total == 0:
            return 0.0
        
        correct = self.data['gestures'][gesture]['correct']
        return (correct / total) * 100
    
    def get_overall_accuracy(self):
        """Get overall system accuracy"""
        total_predictions = 0
        total_correct = 0
        
        for gesture_data in self.data['gestures'].values():
            total_predictions += gesture_data['total']
            total_correct += gesture_data['correct']
        
        if total_predictions == 0:
            return 0.0
        
        return (total_correct / total_predictions) * 100
    
    def get_gesture_stats(self):
        """Get statistics for all gestures"""
        stats = {}
        for gesture, data in self.data['gestures'].items():
            accuracy = self.get_gesture_accuracy(gesture)
            avg_confidence = np.mean(data['confidences']) if data['confidences'] else 0
            
            stats[gesture] = {
                'accuracy': accuracy,
                'samples': data['total'],
                'avg_confidence': avg_confidence,
                'correct': data['correct']
            }
        
        return stats
    
    def get_best_model(self):
        """Get best performing model"""
        if not self.data['models']:
            return None
        return max(self.data['models'], key=lambda x: x['accuracy'])
    
    def get_session_summary(self):
        """Get session summary statistics"""
        sessions = self.data['sessions']
        if not sessions:
            return {}
        
        total_sessions = len(sessions)
        total_duration = sum(s.get('duration', 0) for s in sessions)
        successful = sum(1 for s in sessions if s.get('status') == 'success')
        
        return {
            'total_sessions': total_sessions,
            'total_duration': total_duration,
            'successful': successful,
            'success_rate': (successful / total_sessions * 100) if total_sessions > 0 else 0
        }
    
    def export_report(self, filename='report.json'):
        """Export comprehensive analytics report"""
        report = {
            'generated': datetime.now().isoformat(),
            'overall_accuracy': self.get_overall_accuracy(),
            'gesture_stats': self.get_gesture_stats(),
            'session_summary': self.get_session_summary(),
            'best_model': self.get_best_model(),
            'total_data_points': sum(g['total'] for g in self.data['gestures'].values())
        }
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        return report

class PerformanceMonitor:
    """Monitor real-time performance metrics"""
    
    def __init__(self):
        self.metrics = {
            'fps': [],
            'detection_time': [],
            'inference_time': [],
            'buffer_fill_time': []
        }
    
    def record_fps(self, fps):
        """Record FPS"""
        self.metrics['fps'].append(fps)
        if len(self.metrics['fps']) > 300:  # Keep last 300 samples
            self.metrics['fps'].pop(0)
    
    def record_detection_time(self, time_ms):
        """Record detection time"""
        self.metrics['detection_time'].append(time_ms)
        if len(self.metrics['detection_time']) > 300:
            self.metrics['detection_time'].pop(0)
    
    def record_inference_time(self, time_ms):
        """Record inference time"""
        self.metrics['inference_time'].append(time_ms)
        if len(self.metrics['inference_time']) > 300:
            self.metrics['inference_time'].pop(0)
    
    def get_average_fps(self):
        """Get average FPS"""
        return np.mean(self.metrics['fps']) if self.metrics['fps'] else 0
    
    def get_average_detection_time(self):
        """Get average detection time in ms"""
        return np.mean(self.metrics['detection_time']) if self.metrics['detection_time'] else 0
    
    def get_average_inference_time(self):
        """Get average inference time in ms"""
        return np.mean(self.metrics['inference_time']) if self.metrics['inference_time'] else 0
    
    def get_summary(self):
        """Get performance summary"""
        return {
            'avg_fps': self.get_average_fps(),
            'avg_detection_time': self.get_average_detection_time(),
            'avg_inference_time': self.get_average_inference_time(),
            'samples': len(self.metrics['fps'])
        }
