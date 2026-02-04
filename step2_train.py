#!/usr/bin/env python3
"""
TALKIE - SIMPLE WORKING VERSION
Step 2: TRAIN THE MODEL
"""
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
import pickle

def train_model():
    """Train the machine learning model"""
    
    csv_file = 'data/landmarks.csv'
    
    if not os.path.exists(csv_file):
        print("❌ No training data found!")
        print("   Run 'python step1_collect.py' first")
        return False
    
    print("\n" + "="*60)
    print("TRAINING MODEL")
    print("="*60)
    
    # Load data
    print("\n1. Loading training data...")
    data = pd.read_csv(csv_file)
    print(f"   ✓ Loaded {len(data)} samples")
    
    X = data.iloc[:, :-1].values
    y = data.iloc[:, -1].values
    print(f"   ✓ Features shape: {X.shape}")
    
    # Normalize
    print("\n2. Normalizing features...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    print("   ✓ Normalized")
    
    # Split data
    print("\n3. Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"   ✓ Train: {len(X_train)} | Test: {len(X_test)}")
    
    # Train
    print("\n4. Training Random Forest...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    print("   ✓ Training complete")
    
    # Evaluate
    print("\n5. Evaluating model...")
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"   ✓ Accuracy: {accuracy * 100:.2f}%")
    
    # Save
    print("\n6. Saving model...")
    os.makedirs('models', exist_ok=True)
    model_data = {
        'model': model,
        'scaler': scaler,
        'accuracy': accuracy,
        'characters': list(set(y))
    }
    with open('models/talkie_model.p', 'wb') as f:
        pickle.dump(model_data, f)
    print("   ✓ Model saved to models/talkie_model.p")
    
    print("\n" + "="*60)
    print("✅ MODEL TRAINING COMPLETE!")
    print(f"   Accuracy: {accuracy * 100:.2f}%")
    print("   You can now use the model!")
    print("="*60)
    
    return True

if __name__ == "__main__":
    train_model()
