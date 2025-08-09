import pandas as pd
import matplotlib.pyplot as plt
import time

# Enable interactive mode for live updates
plt.ion()

# Function to update histograms dynamically
def update_histograms():
    while True:
        try:
            # Load the latest dataset
            df = pd.read_csv("prepared_weather_data.csv")  # Ensure correct file path
            
            # Clear the previous plot
            plt.clf()

            # Create a figure with 3 subplots (Temperature, Humidity, Wind Speed)
            fig, axes = plt.subplots(1, 3, figsize=(15, 5))  

            # Temperature Histogram
            axes[0].hist(df["temperature"], bins=10, color="skyblue", edgecolor="black")
            axes[0].set_xlabel("Temperature (°C)")
            axes[0].set_ylabel("Frequency")
            axes[0].set_title("Live Temperature Distribution")

            # Humidity Histogram
            axes[1].hist(df["humidity"], bins=10, color="lightgreen", edgecolor="black")
            axes[1].set_xlabel("Humidity (%)")
            axes[1].set_ylabel("Frequency")
            axes[1].set_title("Live Humidity Distribution")

            # Wind Speed Histogram
            axes[2].hist(df["wind_speed"], bins=10, color="salmon", edgecolor="black")
            axes[2].set_xlabel("Wind Speed (kph)")
            axes[2].set_ylabel("Frequency")
            axes[2].set_title("Live Wind Speed Distribution")

            # Adjust layout and show updated plots
            plt.tight_layout()
            plt.pause(5)  # Update every 5 seconds

        except Exception as e:
            print(f"Error: {e}")

# Run the live update function
update_histograms()
