"""
Quick test/demo mode for Talkie
Creates sample data and trains a basic model for testing
"""
import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

def create_sample_data():
    """Create sample landmark data for testing"""
    print("\n=== CREATING SAMPLE DATA ===")
    
    gestures = ['HELLO', 'GOODBYE', 'THANKS', 'PLEASE', 'YES']
    data = []
    
    # Create 300 samples per gesture (1500 total)
    samples_per_gesture = 300
    num_features = 63  # 21 landmarks * 3 (x, y, z)
    
    for gesture in gestures:
        print(f"Generating data for '{gesture}'... ", end='')
        # Create synthetic data with small noise around gesture-specific centers
        gesture_center = np.random.rand(num_features)
        for i in range(samples_per_gesture):
            # Add small noise to gesture center
            noisy_sample = gesture_center + np.random.normal(0, 0.05, num_features)
            # Clip to [0, 1] range
            noisy_sample = np.clip(noisy_sample, 0, 1)
            data_point = list(noisy_sample) + [gesture]
            data.append(data_point)
        print(f"✓ ({samples_per_gesture} samples)")
    
    # Save to CSV
    os.makedirs('data', exist_ok=True)
    df = pd.DataFrame(data)
    df.to_csv('data/landmarks.csv', index=False, header=False)
    print(f"\n✓ Created {len(data)} total samples in data/landmarks.csv")
    return len(data)

def train_model():
    """Train the RandomForest model"""
    print("\n=== TRAINING MODEL ===")
    
    # Load data
    data = pd.read_csv('data/landmarks.csv', header=None)
    print(f"Loaded {len(data)} samples")
    
    # Separate features and labels
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]
    
    print(f"Features shape: {X.shape}")
    print(f"Classes: {y.unique()}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"Training on {len(X_train)} samples, testing on {len(X_test)} samples")
    
    # Train model
    print("Training RandomForest classifier... ", end='')
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    print("✓")
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
    
    # Save model
    os.makedirs('models', exist_ok=True)
    with open('models/talkie_model.p', 'wb') as f:
        pickle.dump(model, f)
    print("✓ Model saved to models/talkie_model.p")
    
    return accuracy

if __name__ == "__main__":
    print("\n" + "="*50)
    print("TALKIE - QUICK SETUP & DEMO")
    print("="*50)
    
    # Create sample data
    num_samples = create_sample_data()
    
    # Train model
    accuracy = train_model()
    
    print("\n" + "="*50)
    print("✓ SETUP COMPLETE!")
    print("="*50)
    print(f"\nYou now have:")
    print(f"  • {num_samples} training samples in data/landmarks.csv")
    print(f"  • A trained model with {accuracy*100:.2f}% accuracy")
    print(f"\nNext steps:")
    print(f"  1. Run: python main.py")
    print(f"  2. Select Option 3 to launch Talkie")
    print(f"  3. Make hand gestures to test the system")
    print(f"\nOr for real data collection:")
    print(f"  1. Run: python main.py")
    print(f"  2. Select Option 1 and collect real hand gesture data")
    print(f"  3. Select Option 2 to retrain the model")
