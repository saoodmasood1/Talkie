import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

# 1. Load the data you collected
data = pd.read_csv('data/landmarks.csv', header=None)

# 2. Separate the "Features" (coordinates) from the "Labels" (the words)
# The last column is the word, all columns before it are coordinates
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

# 3. Split into training and testing sets (80% to learn, 20% to test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"Training on {len(X_train)} samples...")

# 4. Initialize and Train the Model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# 5. Check how "smart" the model is
y_predict = model.predict(X_test)
score = accuracy_score(y_test, y_predict)

print(f"Talkie's Accuracy: {score * 100:.2f}%")

# 6. Save the model so we can use it in our final app
with open('models/talkie_model.p', 'wb') as f:
    pickle.dump(model, f)

print("Model saved successfully in 'models/talkie_model.p'!")
