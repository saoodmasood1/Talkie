"""
Talkie - Simple Trainer
Trains the model from collected landmarks data
"""
import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.preprocessing import StandardScaler
import pickle
import os

class TrainerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Talkie - Model Trainer")
        self.root.geometry("600x400")
        self.root.config(bg="#1e1e1e")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup trainer UI"""
        # Title
        title = tk.Label(self.root, text="🧠 Training Model", font=("Arial", 24, "bold"),
                        fg="#00ff00", bg="#1e1e1e")
        title.pack(pady=20)
        
        # Instructions
        instr = tk.Label(self.root, text="Train model from collected hand gesture data",
                        font=("Arial", 12), fg="#00ccff", bg="#1e1e1e")
        instr.pack(pady=10)
        
        # Check data button
        check_btn = tk.Button(self.root, text="📊 Check Training Data", command=self.check_data,
                             font=("Arial", 12, "bold"), bg="#0099ff", fg="#ffffff",
                             padx=20, pady=10)
        check_btn.pack(pady=5)
        
        # Train button
        train_btn = tk.Button(self.root, text="▶ Train Model", command=self.train_model,
                             font=("Arial", 14, "bold"), bg="#00ff00", fg="#000000",
                             padx=20, pady=12)
        train_btn.pack(pady=10)
        
        # Output text
        self.output_text = tk.Text(self.root, height=12, width=70, bg="#2d2d2d", 
                                   fg="#00ff00", font=("Courier", 9))
        self.output_text.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Button frame
        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(pady=10)
        
        close_btn = tk.Button(btn_frame, text="❌ Close", command=self.root.destroy,
                             font=("Arial", 11, "bold"), bg="#666666", fg="#ffffff",
                             padx=15, pady=8)
        close_btn.pack()
        
        self.log("Talkie Trainer Ready!")
        self.log("=" * 50)
    
    def log(self, message):
        """Log message to output"""
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.output_text.update()
    
    def check_data(self):
        """Check if training data exists"""
        if not os.path.exists('data/landmarks.csv'):
            messagebox.showerror("No Data", "No training data found! Please use 'Train Model' first.")
            return
        
        try:
            data = pd.read_csv('data/landmarks.csv')
            self.log(f"\n✓ Training Data Found!")
            self.log(f"  Total samples: {len(data)}")
            self.log(f"  Features: {len(data.columns) - 1}")
            
            labels = data.iloc[:, -1].unique()
            self.log(f"  Characters trained: {', '.join(sorted(labels))}")
            
            for char in sorted(labels):
                count = (data.iloc[:, -1] == char).sum()
                self.log(f"    {char}: {count} samples")
        except Exception as e:
            messagebox.showerror("Error", f"Could not read data: {e}")
    
    def train_model(self):
        """Train the model"""
        if not os.path.exists('data/landmarks.csv'):
            messagebox.showerror("No Data", "No training data found! Please collect data first.")
            self.log("\n✗ ERROR: No training data!")
            return
        
        self.log("\n" + "=" * 50)
        self.log("🚀 Starting Model Training...")
        self.log("=" * 50)
        
        try:
            # Load data
            self.log("\n1️⃣  Loading data...")
            data = pd.read_csv('data/landmarks.csv')
            self.log(f"   ✓ Loaded {len(data)} samples")
            
            # Prepare features and labels
            self.log("\n2️⃣  Preparing features and labels...")
            X = data.iloc[:, :-1].values
            y = data.iloc[:, -1].values
            self.log(f"   ✓ Features shape: {X.shape}")
            self.log(f"   ✓ Labels: {len(set(y))} unique characters")
            
            # Normalize features
            self.log("\n3️⃣  Normalizing features...")
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)
            self.log("   ✓ Features normalized")
            
            # Split data
            self.log("\n4️⃣  Splitting data (80% train, 20% test)...")
            X_train, X_test, y_train, y_test = train_test_split(
                X_scaled, y, test_size=0.2, random_state=42, stratify=y
            )
            self.log(f"   ✓ Train samples: {len(X_train)}")
            self.log(f"   ✓ Test samples: {len(X_test)}")
            
            # Train model
            self.log("\n5️⃣  Training Random Forest Classifier...")
            model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
            model.fit(X_train, y_train)
            self.log("   ✓ Model trained!")
            
            # Evaluate
            self.log("\n6️⃣  Evaluating model...")
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
            recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
            f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
            
            self.log(f"   ✓ Accuracy:  {accuracy * 100:.2f}%")
            self.log(f"   ✓ Precision: {precision * 100:.2f}%")
            self.log(f"   ✓ Recall:    {recall * 100:.2f}%")
            self.log(f"   ✓ F1-Score:  {f1 * 100:.2f}%")
            
            # Save model
            self.log("\n7️⃣  Saving model...")
            os.makedirs('models', exist_ok=True)
            model_data = {
                'model': model,
                'scaler': scaler,
                'accuracy': accuracy,
                'classes': list(set(y))
            }
            with open('models/talkie_model.p', 'wb') as f:
                pickle.dump(model_data, f)
            self.log("   ✓ Model saved to 'models/talkie_model.p'")
            
            self.log("\n" + "=" * 50)
            self.log("✅ TRAINING COMPLETE!")
            self.log("=" * 50)
            self.log("\nYou can now use 'Start Talkie' to recognize gestures!")
            
            messagebox.showinfo("Success", f"Model trained successfully!\nAccuracy: {accuracy * 100:.2f}%")
            
        except Exception as e:
            self.log(f"\n✗ ERROR: {e}")
            messagebox.showerror("Training Error", f"Error during training: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainerApp(root)
    root.mainloop()
