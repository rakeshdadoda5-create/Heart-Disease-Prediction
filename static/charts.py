import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folder
os.makedirs("static/charts", exist_ok=True)

# Read Dataset
df = pd.read_csv("heart.csv")

# -----------------------------
# Age Distribution
# -----------------------------
plt.figure(figsize=(6,4))
plt.hist(df["age"], bins=10, color="skyblue", edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("static/charts/age.png")
plt.close()

# -----------------------------
# Gender Distribution
# -----------------------------
plt.figure(figsize=(5,5))
df["sex"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    labels=["Female","Male"],
    colors=["pink","lightblue"]
)
plt.ylabel("")
plt.title("Gender Distribution")
plt.tight_layout()
plt.savefig("static/charts/gender.png")
plt.close()

# -----------------------------
# Cholesterol Distribution
# -----------------------------
plt.figure(figsize=(6,4))
plt.hist(df["chol"], bins=12, color="orange", edgecolor="black")
plt.title("Cholesterol Distribution")
plt.xlabel("Cholesterol")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("static/charts/cholesterol.png")
plt.close()

# -----------------------------
# Heart Disease Distribution
# -----------------------------
plt.figure(figsize=(6,4))
df["target"].value_counts().plot(
    kind="bar",
    color=["green","red"]
)
plt.xticks([0,1],["No Disease","Disease"], rotation=0)
plt.title("Heart Disease Distribution")
plt.ylabel("Patients")
plt.tight_layout()
plt.savefig("static/charts/target.png")
plt.close()

print("✅ All charts generated successfully!")