import pandas as pd
import joblib
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("heart.csv")

print(df["target"].value_counts())

print(df.head())
print(df.info())

print(df.describe())

print(df.isnull().sum())
X = df.drop("target", axis=1)

y = df["target"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)
model = LogisticRegression()

model.fit(X_train, y_train)
prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, prediction)

print("Accuracy =", accuracy)
joblib.dump(model, "model.pkl")

joblib.dump(scaler, "scaler.pkl")
