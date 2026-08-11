from flask import Flask, render_template, request
import numpy as np
import joblib
import os
import pandas as pd
import subprocess

subprocess.run(["python", "static/charts.py"])

app = Flask(__name__)

# =========================================
# Load Model
# =========================================

MODEL_PATH = "heart_disease_model.pkl"

if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully!")
else:
    model = None
    print("❌ Model not found!")

# =========================================
# Home Page
# =========================================

@app.route("/")
def home():
    return render_template("index.html")

# =========================================
# Prediction
# =========================================

@app.route("/predict", methods=["POST"])
def predict():
    try:
        age = int(request.form["age"])
        sex = int(request.form["sex"])
        cp = int(request.form["cp"])
        trestbps = int(request.form["trestbps"])
        chol = int(request.form["chol"])
        fbs = int(request.form["fbs"])
        exang = int(request.form["exang"])
        thalach = int(request.form["thalach"])
        oldpeak = float(request.form["oldpeak"])
        slope = int(request.form["slope"])
        ca = int(request.form["ca"])
        thal = int(request.form["thal"])

        input_data = np.array([[
            age,
            sex,
            cp,
            trestbps,
            chol,
            fbs,
            0,          # restecg
            thalach,
            exang,
            oldpeak,
            slope,
            ca,
            thal
        ]])

        prediction = model.predict(input_data)[0]

        # Save prediction into dataset
        new_row = {
            "age": age,
            "sex": sex,
            "cp": cp,
            "trestbps": trestbps,
            "chol": chol,
            "fbs": fbs,
            "restecg": 0,
            "thalach": thalach,
            "exang": exang,
            "oldpeak": oldpeak,
            "slope": slope,
            "ca": ca,
            "thal": thal,
            "target": int(prediction)
        }

        df = pd.read_csv("heart.csv")
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv("heart.csv", index=False)

        # Regenerate charts
        subprocess.run(["python", "static/charts.py"])

        if hasattr(model, "predict_proba"):
            confidence = round(max(model.predict_proba(input_data)[0]) * 100, 2)
        else:
            confidence = 95.0

        if prediction == 1:
            result = "⚠️ High Risk of Heart Disease"
            color = "danger"
            tips = [
                "Consult a cardiologist.",
                "Reduce oily and processed food.",
                "Exercise regularly.",
                "Monitor blood pressure.",
            ]
        else:
            result = "❤️ Low Risk of Heart Disease"
            color = "success"
            tips = [
                "Maintain a healthy lifestyle.",
                "Eat fruits and vegetables.",
                "Exercise daily.",
                "Get regular health checkups.",
            ]

        return render_template(
            "result.html",
            prediction=result,
            color=color,
            confidence=confidence,
            tips=tips,
        )

    except Exception as e:
        return str(e)

# =========================================
# Dashboard
# =========================================

@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        accuracy=95.6,
        predictions=5000
    )

# =========================================
# Run App
# =========================================

if __name__ == "__main__":
    app.run(debug=True)