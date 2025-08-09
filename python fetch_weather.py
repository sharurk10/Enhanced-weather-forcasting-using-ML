import requests
import csv
import time
import os
import unicodedata

# Function to normalize city names
def normalize_city_name(city):
    return unicodedata.normalize('NFKD', city).encode('ASCII', 'ignore').decode('utf-8')

# Ensure "weather_data" and "logs" directories exist
os.makedirs("weather_data", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Read city names from CSV
csv_file = "indian_cities.csv"  # Ensure the correct CSV file path
cities = []

with open(csv_file, newline='', encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cities.append(normalize_city_name(row["city"]))  # Ensure correct column name

# Weather API details
API_KEY = "108b2ae106464e40822132823252202"  # Replace with your actual API key
BASE_URL = "http://api.weatherapi.com/v1/current.json"
csv_output = "weather_data/weather_data.csv"

# CSV Headers
csv_headers = ["City", "Temperature (°C)", "Humidity (%)", "Condition", "Wind Speed (km/h)"]

# Function to fetch and update weather data
def update_weather_data():
    error_cities = []  # List to store cities with errors

    # Open CSV file in append mode to update existing data
    with open(csv_output, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(csv_headers)  # Write headers

        for city in cities:
            params = {"key": API_KEY, "q": city}
            response = requests.get(BASE_URL, params=params)
            data = response.json()

            if "error" in data:
                error_cities.append(city)  # Store failed cities
            else:
                temp = data["current"]["temp_c"]
                humidity = data["current"]["humidity"]
                condition = data["current"]["condition"]["text"]
                wind_speed = data["current"]["wind_kph"]

                writer.writerow([city, temp, humidity, condition, wind_speed])
                print(f"✅ Updated data for {city}")

    # Save failed cities to a log file
    if error_cities:
        with open("logs/failed_cities.txt", "w", encoding="utf-8") as log_file:
            log_file.write("\n".join(error_cities))

    print("🔄 Weather data updated!")

# Run the update function every 30 minutes
while True:
    update_weather_data()
    print("⏳ Waiting 30 minutes for next update...")
    time.sleep(1800)  # Wait 30 minutes (1800 seconds)
