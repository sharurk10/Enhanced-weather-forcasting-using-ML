import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load the prepared dataset
df = pd.read_csv("prepared_weather_data.csv")

# Select features and target variable
features = ["temperature", "humidity", "wind_speed"]
target = "rainfall"

X = df[features]  # Input variables
y = df[target]    # Target variable

# Split into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Evaluate performance
mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.2f}")

# Save the trained model
import joblib
joblib.dump(model, "rainfall_prediction_model.pkl")

print("Model training complete! Saved as rainfall_prediction_model.pkl")
