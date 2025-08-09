import os
import time

csv_file = "cleaned_weather_data.csv"

while True:
    if os.path.exists(csv_file):
        size = os.path.getsize(csv_file)
        print(f"📊 Current file size: {size} bytes")

        time.sleep(10)  # Wait 10 seconds

        new_size = os.path.getsize(csv_file)
        if new_size > size:
            print("✅ Data is updating!")
        else:
            print("⚠️ No new updates!")

    else:
        print("⚠️ File not found!")

    time.sleep(60)  # Check again after 1 minute
