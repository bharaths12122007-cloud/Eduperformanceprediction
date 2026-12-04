
import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load Kaggle dataset
data = pd.read_csv("dataset/kaggle_student_data.csv")

print("Dataset Loaded Successfully!")
print("Total Students:", len(data))

# Select input features
X = data[[
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2"
]]

# Select target
y = data["G3"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create AI model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

# Train model
print("Training AI Model...")
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Training Completed!")
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))

# Save model
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/model.pkl")

print("Model Saved Successfully!")
