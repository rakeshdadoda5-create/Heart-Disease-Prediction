# =========================================
# Heart Disease Prediction System
# train_model.py
# =========================================

import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# =========================================
# Load Dataset
# =========================================

print("Loading dataset...")

df = pd.read_csv("heart.csv")
df.columns = df.columns.str.lower()

print("Dataset loaded successfully!")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# =========================================
# Features & Target
# =========================================

X = df.drop("target", axis=1)
y = df["target"]

# =========================================
# Train-Test Split
# =========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# =========================================
# Train Model
# =========================================

print("\nTraining Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Model training completed!")

# =========================================
# Evaluate Model
# =========================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n==============================")
print(f"Accuracy : {accuracy * 100:.2f}%")
print("==============================")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# =========================================
# Save Model
# =========================================

MODEL_PATH = "heart_disease_model.pkl"

joblib.dump(model, MODEL_PATH)

size = os.path.getsize(MODEL_PATH)

print(f"\n✅ Model saved successfully!")
print(f"Location : {MODEL_PATH}")
print(f"File Size: {size:,} bytes")

# =========================================
# Save Feature Names
# =========================================

joblib.dump(list(X.columns), "feature_names.pkl")

print("✅ Feature names saved as feature_names.pkl")

# =========================================
# Test Saved Model
# =========================================

loaded_model = joblib.load(MODEL_PATH)

sample_prediction = loaded_model.predict(X.iloc[:1])

print("\nModel verification successful!")
print("Sample Prediction:", sample_prediction[0])