"""
TALKIE ADVANCED TRAINER
Enhanced model training with visualization and real-time feedback
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, classification_report
import json
import time
from advanced_ui import AdvancedUI, Icons, Colors
from advanced_model_manager import ModelManager, ModelTrainer, GestureLibrary
from advanced_analytics import Analytics

class AdvancedTrainer:
    """Advanced training system with monitoring"""
    
    def __init__(self):
        self.ui = AdvancedUI()
        self.model_manager = ModelManager()
        self.analytics = Analytics()
        self.gesture_library = GestureLibrary()
        self.scaler = StandardScaler()
    
    def load_and_preprocess_data(self, csv_path='data/landmarks.csv'):
        """Load and preprocess training data"""
        self.ui.show_info("Loading training data...")
        
        try:
            data = pd.read_csv(csv_path, header=None)
            
            # Separate features and labels
            X = data.iloc[:, :-1].values
            y = data.iloc[:, -1].values
            
            # Normalize features
            X_scaled = self.scaler.fit_transform(X)
            
            self.ui.show_success(f"Loaded {len(data)} samples with {X.shape[1]} features")
            return X_scaled, y
            
        except FileNotFoundError:
            self.ui.show_error(f"Data file not found: {csv_path}")
            return None, None
        except Exception as e:
            self.ui.show_error(f"Error loading data: {e}")
            return None, None
    
    def train_model(self, X, y, model_type='rf', train_size=0.8):
        """Train model with advanced options"""
        if X is None or y is None:
            return None
        
        self.ui.show_info(f"Splitting data ({train_size*100:.0f}% train, {(1-train_size)*100:.0f}% test)...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=1-train_size, random_state=42, stratify=y
        )
        
        self.ui.show_info(f"Training set: {len(X_train)} samples")
        self.ui.show_info(f"Test set: {len(X_test)} samples")
        
        # Train model
        start_time = time.time()
        self.ui.show_info(f"Training {model_type.upper()} model...")
        
        if model_type == 'rf':
            model = ModelTrainer.train_random_forest(X_train, y_train)
        elif model_type == 'gb':
            model = ModelTrainer.train_gradient_boosting(X_train, y_train)
        elif model_type == 'svm':
            model = ModelTrainer.train_svm(X_train, y_train)
        else:
            model = ModelTrainer.train_random_forest(X_train, y_train)
        
        training_time = time.time() - start_time
        
        # Evaluate
        metrics = ModelTrainer.evaluate_model(model, X_test, y_test)
        
        self.ui.show_success(f"Training completed in {training_time:.2f} seconds")
        
        # Show results
        self._display_training_results(metrics, model, y_test)
        
        # Log analytics
        num_gestures = len(np.unique(y_train))
        self.analytics.log_model_training(
            metrics['accuracy'],
            num_gestures,
            training_time
        )
        
        # Save model
        model_name = f'talkie_model_{model_type}'
        self.model_manager.save_model(
            model,
            model_name,
            metrics['accuracy'],
            num_gestures,
            model_type.upper()
        )
        
        return model, metrics
    
    def _display_training_results(self, metrics, model, y_test):
        """Display training results"""
        stats = {
            'Accuracy': f"{metrics['accuracy']*100:.2f}%",
            'Precision': f"{metrics['precision']*100:.2f}%",
            'Recall': f"{metrics['recall']*100:.2f}%",
            'F1-Score': f"{metrics['f1']*100:.2f}%"
        }
        
        self.ui.show_stats(stats)
        self.ui.show_success("Model training completed successfully!")
    
    def compare_algorithms(self, X, y):
        """Compare different algorithms"""
        if X is None or y is None:
            return None
        
        self.ui.show_header("Algorithm Comparison", "Evaluating different ML algorithms")
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        algorithms = {
            'Random Forest': ('rf', ModelTrainer.train_random_forest),
            'Gradient Boosting': ('gb', ModelTrainer.train_gradient_boosting),
            'SVM': ('svm', ModelTrainer.train_svm)
        }
        
        results = {}
        
        for name, (code, trainer) in algorithms.items():
            self.ui.show_info(f"Training {name}...")
            try:
                model = trainer(X_train, y_train)
                metrics = ModelTrainer.evaluate_model(model, X_test, y_test)
                results[name] = metrics
                self.ui.show_success(f"{name}: {metrics['accuracy']*100:.2f}% accuracy")
            except Exception as e:
                self.ui.show_error(f"Failed to train {name}: {e}")
        
        # Show comparison
        self._display_algorithm_comparison(results)
        
        return results
    
    def _display_algorithm_comparison(self, results):
        """Display algorithm comparison"""
        comparison = {
            name: f"{metrics['accuracy']*100:.2f}%"
            for name, metrics in results.items()
        }
        self.ui.show_stats(comparison)

class DataAugmentation:
    """Data augmentation techniques"""
    
    @staticmethod
    def add_noise(data, noise_level=0.05):
        """Add Gaussian noise to data"""
        noise = np.random.normal(0, noise_level, data.shape)
        return data + noise
    
    @staticmethod
    def rotate_gesture(data, angle_range=10):
        """Simulate gesture rotation (simplified)"""
        angle = np.random.uniform(-angle_range, angle_range)
        rotation_factor = 1 + angle / 100
        return data * rotation_factor
    
    @staticmethod
    def scale_gesture(data, scale_range=(0.8, 1.2)):
        """Scale gesture size"""
        scale = np.random.uniform(scale_range[0], scale_range[1])
        return data * scale
    
    @staticmethod
    def augment_dataset(X, y, n_augmentations=1):
        """Augment entire dataset"""
        X_augmented = [X]
        y_augmented = [y]
        
        for _ in range(n_augmentations):
            # Apply random augmentations
            X_noisy = DataAugmentation.add_noise(X)
            X_augmented.append(X_noisy)
            y_augmented.append(y)
            
            X_rotated = DataAugmentation.rotate_gesture(X)
            X_augmented.append(X_rotated)
            y_augmented.append(y)
        
        return np.vstack(X_augmented), np.hstack(y_augmented)
