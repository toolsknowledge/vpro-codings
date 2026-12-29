
import pandas as pd

from sklearn.preprocessing import OrdinalEncoder, LabelEncoder
from sklearn.naive_bayes import CategoricalNB

# --------------------------------------------------
# STEP 1: Prepare the Dataset
# --------------------------------------------------

data = {
    "Outlook": [
        "Sunny", "Sunny", "Overcast", "Rain",
        "Rain", "Rain", "Overcast", "Sunny",
        "Sunny", "Rain", "Sunny", "Overcast",
        "Overcast", "Rain"
    ],
    # Model - understands only numerical values
    # Sunny - 0
    # Overcast - 1
    # Rain - 2


    "Temperature": [
        "Hot", "Hot", "Hot", "Mild",
        "Cool", "Cool", "Cool", "Mild",
        "Cool", "Mild", "Mild", "Mild",
        "Hot", "Mild"
    ],

    "Humidity": [
        "High", "High", "High", "High",
        "Normal", "Normal", "Normal", "High",
        "Normal", "Normal", "Normal", "High",
        "Normal", "High"
    ],

    "Wind": [
        "Weak", "Strong", "Weak", "Weak",
        "Weak", "Strong", "Strong", "Weak",
        "Weak", "Weak", "Strong", "Strong",
        "Weak", "Strong"
    ],

    "PlayTennis": [
        "No", "No", "Yes", "Yes",
        "Yes", "No", "Yes", "No",
        "Yes", "Yes", "Yes", "Yes",
        "Yes", "No"
    ]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# --------------------------------------------------
# STEP 2: Separate Input and Output
# --------------------------------------------------
# Features
X = df.drop("PlayTennis", axis=1)
# Label
y = df["PlayTennis"]

# --------------------------------------------------
# STEP 3: Convert Categorical Data into Numbers
# --------------------------------------------------

encoder = OrdinalEncoder()

X_encoded = encoder.fit_transform(X)


label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)


print("\nEncoded Input Features:")
print(X_encoded)

print("\nEncoded Target:")
print(y_encoded)

# --------------------------------------------------
# STEP 4: Create Naive Bayes Model
# --------------------------------------------------
model = CategoricalNB(alpha=1)

# --------------------------------------------------
# STEP 5: Train the Model
# --------------------------------------------------

model.fit(X_encoded, y_encoded)

print("\nModel Training Completed!")

# --------------------------------------------------
# STEP 6: Prepare New Test Data
# --------------------------------------------------

# new_data = pd.DataFrame({
#     "Outlook": ["Sunny"],
#     "Temperature": ["Cool"],
#     "Humidity": ["High"],
#     "Wind": ["Strong"]
# })

new_data = pd.DataFrame({
    "Outlook": ["Overcast"],
    "Temperature": ["Cool"],
    "Humidity": ["Normal"],
    "Wind": ["Weak"]
})

# Convert test data using the same encoder
new_data_encoded = encoder.transform(new_data)

# --------------------------------------------------
# STEP 7: Make Prediction
# --------------------------------------------------

prediction = model.predict(new_data_encoded)

result = label_encoder.inverse_transform(prediction)

print("\nTest Input:")
print(new_data)

print("\nPrediction:")
print("Play Tennis:", result[0])

# --------------------------------------------------
# STEP 8: Display Prediction Probabilities
# --------------------------------------------------

probabilities = model.predict_proba(new_data_encoded)

print("\nPrediction Probabilities:")

for class_name, probability in zip(
    label_encoder.classes_,
    probabilities[0]
):
    print(f"{class_name}: {probability:.4f}")
