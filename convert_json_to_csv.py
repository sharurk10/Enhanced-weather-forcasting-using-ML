import os
import json
import csv

# Folder containing JSON files
json_folder = "weather_data"
csv_file = "weather_data.csv"

def convert_json_to_csv():
    all_data = []

    for file in os.listdir(json_folder):
        if file.endswith(".json"):
            file_path = os.path.join(json_folder, file)
            
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                all_data.append(data)

    # Convert JSON to CSV
    if all_data:
        keys = all_data[0].keys()  # Get headers
        with open(csv_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(all_data)
        
        print(f"✅ JSON data converted and saved to {csv_file}")

# Run the conversion
convert_json_to_csv()
