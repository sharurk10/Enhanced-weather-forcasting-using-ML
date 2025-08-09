import pandas as pd
import ast

def preprocess_data(input_file, output_file):
    # Load the data
    df = pd.read_csv(input_file)

    # Convert string JSON to dictionary
    df["location"] = df["location"].apply(ast.literal_eval)
    df["current"] = df["current"].apply(ast.literal_eval)

    # Extract relevant information
    df["city"] = df["location"].apply(lambda x: x.get("name", ""))
    df["region"] = df["location"].apply(lambda x: x.get("region", ""))
    df["country"] = df["location"].apply(lambda x: x.get("country", ""))

    df["temperature"] = df["current"].apply(lambda x: x.get("temp_c", 0))
    df["humidity"] = df["current"].apply(lambda x: x.get("humidity", 0))
    df["wind_speed"] = df["current"].apply(lambda x: x.get("wind_kph", 0))
    df["last_updated"] = df["current"].apply(lambda x: x.get("last_updated", ""))

    # Drop the original nested columns
    df.drop(["location", "current"], axis=1, inplace=True)

    # Save cleaned data
    df.to_csv(output_file, index=False)

    print(f"Preprocessing complete! Cleaned data saved to {output_file}")

# Run the script directly
if __name__ == "__main__":
    preprocess_data("weather_data.csv", "cleaned_weather_data.csv")
