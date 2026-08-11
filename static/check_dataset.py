import pandas as pd

df = pd.read_csv("heart.csv")

print(df["target"].value_counts())