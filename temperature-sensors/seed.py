import csv
import random
from datetime import datetime, timedelta

# Parameters
num_rows = 1000  # interpreted as number of timestamps
fault_rate = 0.01  # 1%
normal_min, normal_max = 3.0, 5.0
external_min, external_max = -10, 45
sensors = [1, 2, 3, 4, 5]

# Start timestamp
start_time = datetime.now()

def generate_internal_temp():
    # Mostly within normal range, occasionally outside
    if random.random() < 0.1:  # 10% chance of anomaly
        return round(random.uniform(normal_min - 6, normal_max + 6), 1)
    else:
        return round(random.uniform(normal_min, normal_max), 1)

def determine_fan_speed(internal_temp):
    if internal_temp < normal_min - 1 or internal_temp > normal_max + 1:
        if internal_temp < normal_min - 2 or internal_temp > normal_max + 2:
            return "High"
        else:
            return "Low"
    return "Off"

def determine_fault(internal_temp, external_temp, fan_speed):
    fault = False
    # Rule 1: More than 5 degrees outside normal range
    if internal_temp < normal_min - 5 or internal_temp > normal_max + 5:
        fault = True
    # Rule 2: Fan not engaged appropriately
    elif (internal_temp < normal_min - 1 or internal_temp > normal_max + 1) and fan_speed == "Off":
        fault = True
    elif (internal_temp < normal_min - 2 or internal_temp > normal_max + 2) and fan_speed != "High":
        fault = True
    # Rule 3: External temperature bias
    if fault:
        if external_temp > 30 and internal_temp > normal_max + 5:
            fault = True
        elif external_temp < 0 and internal_temp < normal_min - 5:
            fault = True
    return fault

# Generate dataset so every sensor reports at every timestamp
rows = []
timestamp = start_time
num_timestamps = num_rows
for t in range(num_timestamps):
    for sensor_id in sensors:
        internal_temp = generate_internal_temp()
        external_temp = round(random.uniform(external_min, external_max), 1)
        fan_speed = determine_fan_speed(internal_temp)
        fault = determine_fault(internal_temp, external_temp, fan_speed)

        rows.append([
            timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            sensor_id,
            internal_temp,
            external_temp,
            fan_speed,
            int(fault)
        ])

    # Increment timestamp by 10 minutes (all sensors share this timestamp)
    timestamp += timedelta(minutes=10)

total_rows = len(rows)

# Write to CSV
with open("sensor_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Timestamp", "Sensor ID", "Internal Temperature", "External Temperature", "Fan Speed", "Fault"])
    writer.writerows(rows)

print(f"CSV file 'sensor_data.csv' generated with {total_rows} rows ({num_timestamps} timestamps x {len(sensors)} sensors).")