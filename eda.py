import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data
df = pd.read_csv("cleaned_weather_data.csv")

# Display the first few rows
print(df.head())

# Show column names
print("Columns:", df.columns)

# Count unique cities
print("Unique Cities:", df["city"].nunique())
print(df.describe())

# Set style
sns.set_style("whitegrid")

# Temperature Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["temperature"], bins=20, kde=True, color="blue")
plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.show(block=False)  # Show without stopping execution

# Humidity Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["humidity"], bins=20, kde=True, color="green")
plt.title("Humidity Distribution")
plt.xlabel("Humidity (%)")
plt.ylabel("Frequency")
plt.show(block=False)  # Show without stopping execution

# Wind Speed Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["wind_speed"], bins=20, kde=True, color="red")
plt.title("Wind Speed Distribution")
plt.xlabel("Wind Speed (kph)")
plt.ylabel("Frequency")
plt.show()

