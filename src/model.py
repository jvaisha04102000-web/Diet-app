import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Sample Training Data

data = {
    "Age": [20, 22, 25, 28, 30, 35, 40, 45, 50, 55],
    "Weight": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90],
    "Height": [150, 155, 160, 165, 170, 172, 175, 178, 180, 182],
    "Goal": [1, 1, 1, 3, 3, 2, 2, 2, 2, 2],
    "Diet_Type": [
        "Low Calorie",
        "Low Calorie",
        "Low Calorie",
        "Medium Calorie",
        "Medium Calorie",
        "High Calorie",
        "High Calorie",
        "High Calorie",
        "High Calorie",
        "High Calorie"
    ]
}

df = pd.DataFrame(data)

# Features & Target

X = df[["Age", "Weight", "Height", "Goal"]]
y = df["Diet_Type"]

# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model

model = DecisionTreeClassifier()

model.fit(X_train, y_train)

# Prediction

y_pred = model.predict(X_test)

# Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL RESULT =====")
print("Accuracy :", round(accuracy * 100, 2), "%")

# User Prediction

print("\n===== DIET PREDICTION =====")

age = int(input("Enter Age: "))
weight = float(input("Enter Weight: "))
height = float(input("Enter Height: "))

print("\nGoal Codes")
print("1 = Weight Loss")
print("2 = Weight Gain")
print("3 = Maintenance")

goal = int(input("Enter Goal: "))

prediction = model.predict(
    [[age, weight, height, goal]]
)

print("\nRecommended Diet :", prediction[0])