import pandas as pd

# Dataset Load
df = pd.read_csv("../data/Food_dataset.csv")

print("\n===== DATASET LOADED SUCCESSFULLY =====\n")

# First 5 Rows
print(df.head())

print("\n=======================================")

# Total Records
print("\nTotal Foods :", len(df))

# Column Names
print("\nColumns :")
print(df.columns.tolist())

# User Input
print("\n===== USER DETAILS =====")

age = int(input("Enter Age: "))
gender = input("Enter Gender (Male/Female): ")
weight = float(input("Enter Weight (kg): "))
height = float(input("Enter Height (cm): "))

# BMI Calculation
height_m = height / 100
bmi = weight / (height_m ** 2)

print("\n===== BMI RESULT =====")
print("BMI =", round(bmi, 2))

# BMR Calculation
if gender.lower() == "male":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * height - 5 * age - 161

print("\n===== BMR RESULT =====")
print("BMR =", round(bmr, 2))

# TDEE Calculation
tdee = bmr * 1.55

print("\n===== TDEE RESULT =====")
print("TDEE =", round(tdee, 2))

# Goal Selection
print("\n===== FITNESS GOAL =====")
print("1. Weight Loss")
print("2. Weight Gain")
print("3. Weight Maintenance")

choice = int(input("Choose Goal (1/2/3): "))

if choice == 1:
    goal = "Weight Loss"
    target_calories = tdee - 500

elif choice == 2:
    goal = "Weight Gain"
    target_calories = tdee + 500

else:
    goal = "Weight Maintenance"
    target_calories = tdee

print("\n===== CALORIE TARGET =====")
print("Goal :", goal)
print("Target Calories :", round(target_calories))

# SMART MEAL RECOMMENDATION

if choice == 1:  # Weight Loss

    breakfast = df[
        (df["Category"] == "Breakfast") &
        (df["Calories"] <= 200)
    ].sample(1)

    lunch = df[
        (df["Category"] == "Lunch") &
        (df["Calories"] <= 250)
    ].sample(1)

    dinner = df[
        (df["Category"] == "Dinner") &
        (df["Calories"] <= 200)
    ].sample(1)

    snack = df[
        (df["Category"] == "Snack") &
        (df["Calories"] <= 100)
    ].sample(1)

elif choice == 2:  # Weight Gain

    breakfast = df[
        (df["Category"] == "Breakfast") &
        (df["Calories"] >= 180)
    ].sample(1)

    lunch = df[
        (df["Category"] == "Lunch") &
        (df["Calories"] >= 220)
    ].sample(1)

    dinner = df[
        (df["Category"] == "Dinner") &
        (df["Calories"] >= 200)
    ].sample(1)

    snack = df[
        (df["Category"] == "Snack") &
        (df["Calories"] >= 100)
    ].sample(1)

else:  # Maintenance

    breakfast = df[df["Category"] == "Breakfast"].sample(1)
    lunch = df[df["Category"] == "Lunch"].sample(1)
    dinner = df[df["Category"] == "Dinner"].sample(1)
    snack = df[df["Category"] == "Snack"].sample(1)

# Meal Plan Display

print("\n===== RECOMMENDED MEAL PLAN =====")

print(
    f"Breakfast : {breakfast.iloc[0]['Food']} "
    f"({breakfast.iloc[0]['Calories']} Calories)"
)

print(
    f"Lunch     : {lunch.iloc[0]['Food']} "
    f"({lunch.iloc[0]['Calories']} Calories)"
)

print(
    f"Dinner    : {dinner.iloc[0]['Food']} "
    f"({dinner.iloc[0]['Calories']} Calories)"
)

print(
    f"Snack     : {snack.iloc[0]['Food']} "
    f"({snack.iloc[0]['Calories']} Calories)"
)

# Total Calories

total_calories = (
    breakfast.iloc[0]["Calories"]
    + lunch.iloc[0]["Calories"]
    + dinner.iloc[0]["Calories"]
    + snack.iloc[0]["Calories"]
)

print("\n================================")
print("Total Meal Calories :", total_calories)
print("Target Calories     :", round(target_calories))

# Nutrition Analysis

print("\n===== NUTRITION ANALYSIS =====")

difference = abs(target_calories - total_calories)

if total_calories > target_calories:
    print("Status : Above Target Calories")
    print("Excess Calories :", round(difference))

elif total_calories < target_calories:
    print("Status : Below Target Calories")
    print("Calories Needed :", round(difference))

else:
    print("Status : Perfect Match")

# Protein Analysis

total_protein = (
    breakfast.iloc[0]["Protein"]
    + lunch.iloc[0]["Protein"]
    + dinner.iloc[0]["Protein"]
    + snack.iloc[0]["Protein"]
)

required_protein = weight * 0.8

print("\n===== PROTEIN ANALYSIS =====")
print("Protein Consumed :", round(total_protein, 2), "g")
print("Protein Required :", round(required_protein, 2), "g")

if total_protein >= required_protein:
    print("Protein Requirement Met")
else:
    print(
        "Need",
        round(required_protein - total_protein, 2),
        "g More Protein"
    )