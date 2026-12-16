import pandas as pd

# Create a DataFrame
sensor_data = pd.DataFrame({
    "Date": [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00",
        "2026-12-02 11:00"
    ],
    "Temperature": [25, 34, 30, 31, 29, 31],
    "Humidity": [65, 60, 58, 63, 61, 62]
})

# Convert Date column into datetime format
sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])

print(sensor_data)
print(sensor_data.dtypes)