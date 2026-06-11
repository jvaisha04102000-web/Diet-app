import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("../data/Food_dataset.csv")

print("\n===== DATASET SUMMARY =====")

print(df.info())

print("\n===== STATISTICS =====")

print(df.describe())

# -------------------------
# Calories Distribution
# -------------------------

plt.figure(figsize=(8, 5))

plt.hist(df["Calories"], bins=10)

plt.title("Calories Distribution")
plt.xlabel("Calories")
plt.ylabel("Number of Foods")

plt.show()

# -------------------------
# Category Count
# -------------------------

plt.figure(figsize=(8, 5))

df["Category"].value_counts().plot(kind="bar")

plt.title("Food Category Count")
plt.xlabel("Category")
plt.ylabel("Count")

plt.show()

# -------------------------
# Protein Distribution
# -------------------------

plt.figure(figsize=(8, 5))

plt.hist(df["Protein"], bins=10)

plt.title("Protein Distribution")
plt.xlabel("Protein")
plt.ylabel("Number of Foods")

plt.show()