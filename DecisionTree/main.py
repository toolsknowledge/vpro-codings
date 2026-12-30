
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier, plot_tree

# ---------------------------------------------
# STEP 1: Prepare the Dataset
# ---------------------------------------------

data = {
    "Assessment": [
        "Good", "Average", "Good", "Poor", "Good",
        "Average", "Good", "Poor", "Average", "Good"
    ],

    "Assignment": [
        "Yes", "Yes", "No", "No", "Yes",
        "No", "No", "Yes", "No", "Yes"
    ],

    "Project": [
        "Yes", "No", "Yes", "No", "Yes",
        "Yes", "No", "Yes", "No", "Yes"
    ],

    "Result": [
        95, 70, 75, 45, 98,
        80, 75, 65, 58, 89
    ]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)


# ---------------------------------------------
# STEP 2: Categorize Student Performance
# ---------------------------------------------

def categorize_result(marks):

    if marks >= 90:
        return "High"

    elif marks > 65:
        return "Moderate"

    else:
        return "Low"


df["Performance"] = df["Result"].apply(categorize_result)

print("\nDataset with Performance Category:")
print(df)


# ---------------------------------------------
# STEP 3: Separate Features and Target
# ---------------------------------------------

X = df[["Assessment", "Assignment", "Project"]]

y = df["Performance"]

print("\nInput Features:")
print(X)

print("\nTarget Output:")
print(y)


# ---------------------------------------------
# STEP 4: Convert Categorical Data to Numerical
# ---------------------------------------------

X_encoded = pd.get_dummies(X)

print("\nEncoded Features:")
print(X_encoded)


# ---------------------------------------------
# STEP 5: Create Decision Tree Model
# ---------------------------------------------

model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)


# ---------------------------------------------
# STEP 6: Train the Model
# ---------------------------------------------

model.fit(X_encoded, y)

print("\nModel Training Completed!")


# ---------------------------------------------
# STEP 7: Predict Student Performance
# ---------------------------------------------

new_student = pd.DataFrame({
    "Assessment": ["Good"],
    "Assignment": ["Yes"],
    "Project": ["Yes"]
})

new_student_encoded = pd.get_dummies(new_student)

new_student_encoded = new_student_encoded.reindex(
    columns=X_encoded.columns,
    fill_value=0
)

prediction = model.predict(new_student_encoded)

print("\nNew Student Details:")
print(new_student)

print("\nPredicted Performance:", prediction[0])


# ---------------------------------------------
# STEP 8: Predict Probability
# ---------------------------------------------

probabilities = model.predict_proba(new_student_encoded)

print("\nPrediction Probabilities:")

for category, probability in zip(
    model.classes_,
    probabilities[0]
):
    print(f"{category}: {probability * 100:.2f}%")


# ---------------------------------------------
# STEP 9: Visualize Decision Tree
# ---------------------------------------------

plt.figure(figsize=(18, 10))

plot_tree(
    model,
    feature_names=X_encoded.columns,
    class_names=model.classes_,
    filled=True,
    rounded=True,
    fontsize=10
)

plt.title("Decision Tree - Student Performance Prediction")

plt.show()


# ---------------------------------------------
# STEP 10: Display Model Accuracy on Training Data
# ---------------------------------------------

accuracy = model.score(X_encoded, y)

print("\nTraining Accuracy:", accuracy * 100, "%")
