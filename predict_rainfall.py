import pandas as pd
import joblib

# Load the latest cleaned weather data
df = pd.read_csv("cleaned_weather_data.csv")

# Load the trained rainfall prediction model
model = joblib.load("rainfall_prediction_model.pkl")

# Convert city and region names to lowercase for case-insensitive matching
df["city"] = df["city"].str.lower().str.strip()
df["region"] = df["region"].str.lower().str.strip()

# Debug: Show all available city and region names
print("\nAvailable Cities & States in Dataset:\n", df[['city', 'region']].drop_duplicates())

# User input: City or State
city_name = input("\nEnter City Name : ").strip().lower()

# Filter the dataset for the entered city or state
city_data = df[(df["city"] == city_name) | (df["region"] == city_name)]

if city_data.empty:
    print("❌ No data available for the entered location. Please check spelling or try another city/state.")
else:
    # Get the latest available weather data
    latest_data = city_data.iloc[-1]  # Last recorded entry

    # Extract features
    temperature = latest_data["temperature"]
    humidity = latest_data["humidity"]
    wind_speed = latest_data["wind_speed"]

    # Prepare input as a DataFrame
    input_data = pd.DataFrame([[temperature, humidity, wind_speed]], columns=["temperature", "humidity", "wind_speed"])

    # Predict rainfall
    predicted_rainfall = model.predict(input_data)[0]

    # Display results
    print(f"\n🌍 Latest Weather Data for {latest_data['city'].title()}, {latest_data['region'].title()}:")
    print(f"🌡 Temperature: {temperature}°C")
    print(f"💧 Humidity: {humidity}%")
    print(f"💨 Wind Speed: {wind_speed} kph")
    print(f"☔ Predicted Rainfall: {predicted_rainfall:.2f} mm")



