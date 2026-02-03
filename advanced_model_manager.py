"""
TALKIE MODEL MANAGER
Advanced model management and comparison
"""
import os
import pickle
import json
from datetime import datetime
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

class ModelManager:
    """Manage multiple models and versions"""
    
    def __init__(self, models_dir='models'):
        self.models_dir = models_dir
        os.makedirs(models_dir, exist_ok=True)
        self.metadata_file = os.path.join(models_dir, 'metadata.json')
        self.metadata = self._load_metadata()
    
    def _load_metadata(self):
        """Load model metadata"""
        if os.path.exists(self.metadata_file):
            try:
                with open(self.metadata_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_metadata(self):
        """Save model metadata"""
        with open(self.metadata_file, 'w') as f:
            json.dump(self.metadata, f, indent=2, default=str)
    
    def save_model(self, model, name, accuracy, gestures_count, model_type='RandomForest'):
        """Save model with metadata"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'{name}_{timestamp}.p'
        filepath = os.path.join(self.models_dir, filename)
        
        with open(filepath, 'wb') as f:
            pickle.dump(model, f)
        
        self.metadata[name] = {
            'filename': filename,
            'filepath': filepath,
            'timestamp': datetime.now().isoformat(),
            'accuracy': accuracy,
            'gestures': gestures_count,
            'type': model_type,
            'size_mb': os.path.getsize(filepath) / (1024*1024)
        }
        self._save_metadata()
        
        return filepath
    
    def load_model(self, name='talkie_model'):
        """Load model by name"""
        if name not in self.metadata:
            return None
        
        filepath = self.metadata[name]['filepath']
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                return pickle.load(f)
        return None
    
    def list_models(self):
        """List all available models"""
        return self.metadata
    
    def delete_model(self, name):
        """Delete a model"""
        if name in self.metadata:
            filepath = self.metadata[name]['filepath']
            if os.path.exists(filepath):
                os.remove(filepath)
            del self.metadata[name]
            self._save_metadata()
            return True
        return False
    
    def compare_models(self, X_test, y_test):
        """Compare all models on test data"""
        results = {}
        for name, metadata in self.metadata.items():
            try:
                model = self.load_model(name)
                if model:
                    y_pred = model.predict(X_test)
                    results[name] = {
                        'accuracy': accuracy_score(y_test, y_pred),
                        'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
                        'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
                        'f1': f1_score(y_test, y_pred, average='weighted', zero_division=0)
                    }
            except:
                pass
        return results

class ModelTrainer:
    """Train different model types"""
    
    @staticmethod
    def train_random_forest(X_train, y_train, n_estimators=100):
        """Train RandomForest model"""
        model = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
        model.fit(X_train, y_train)
        return model
    
    @staticmethod
    def train_gradient_boosting(X_train, y_train):
        """Train GradientBoosting model"""
        model = GradientBoostingClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        return model
    
    @staticmethod
    def train_svm(X_train, y_train):
        """Train SVM model"""
        model = SVC(kernel='rbf', C=1.0, random_state=42)
        model.fit(X_train, y_train)
        return model
    
    @staticmethod
    def evaluate_model(model, X_test, y_test):
        """Evaluate model performance"""
        y_pred = model.predict(X_test)
        
        return {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_test, y_pred, average='weighted', zero_division=0),
            'f1': f1_score(y_test, y_pred, average='weighted', zero_division=0)
        }
    
    @staticmethod
    def hyperparameter_tuning(X_train, y_train, model_type='rf'):
        """Hyperparameter tuning"""
        if model_type == 'rf':
            best_accuracy = 0
            best_model = None
            best_n = 50
            
            for n_estimators in [50, 100, 150, 200]:
                model = ModelTrainer.train_random_forest(X_train, y_train, n_estimators)
                X_val, X_test, y_val, y_test = train_test_split(X_train, y_train, test_size=0.2)
                accuracy = accuracy_score(y_val, model.predict(X_val))
                
                if accuracy > best_accuracy:
                    best_accuracy = accuracy
                    best_model = model
                    best_n = n_estimators
            
            return best_model, best_n, best_accuracy
        
        return None, None, 0

class GestureLibrary:
    """Manage gesture definitions and metadata"""
    
    def __init__(self, library_file='gesture_library.json'):
        self.library_file = library_file
        self.gestures = self._load_library()
    
    def _load_library(self):
        """Load gesture library"""
        if os.path.exists(self.library_file):
            try:
                with open(self.library_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_library(self):
        """Save gesture library"""
        with open(self.library_file, 'w') as f:
            json.dump(self.gestures, f, indent=2)
    
    def add_gesture(self, name, description, category='general', difficulty='medium'):
        """Add gesture to library"""
        self.gestures[name] = {
            'name': name,
            'description': description,
            'category': category,
            'difficulty': difficulty,
            'created': datetime.now().isoformat(),
            'samples': 0,
            'accuracy': 0.0
        }
        self._save_library()
    
    def update_gesture_stats(self, name, samples, accuracy):
        """Update gesture statistics"""
        if name in self.gestures:
            self.gestures[name]['samples'] = samples
            self.gestures[name]['accuracy'] = accuracy
            self._save_library()
    
    def get_gesture(self, name):
        """Get gesture details"""
        return self.gestures.get(name)
    
    def list_gestures(self):
        """List all gestures"""
        return self.gestures
    
    def get_gestures_by_category(self, category):
        """Get gestures by category"""
        return {k: v for k, v in self.gestures.items() if v.get('category') == category}
    
    def get_statistics(self):
        """Get library statistics"""
        return {
            'total_gestures': len(self.gestures),
            'average_samples': np.mean([g['samples'] for g in self.gestures.values()]) if self.gestures else 0,
            'average_accuracy': np.mean([g['accuracy'] for g in self.gestures.values()]) if self.gestures else 0,
            'categories': list(set(g['category'] for g in self.gestures.values()))
        }
