import pandas as pd
import numpy as np

# Load the cleaned data
df = pd.read_csv("cleaned_weather_data.csv")

# Generate synthetic rainfall based on weather conditions
df["rainfall"] = np.where(df["humidity"] > 80, 
                          np.random.uniform(10, 50, len(df)),  # More rain when humidity is high
                          np.random.uniform(0, 10, len(df)))   # Less rain otherwise

# Save the updated dataset
df.to_csv("prepared_weather_data.csv", index=False)

print("Synthetic rainfall data added! Saved to prepared_weather_data.csv")
