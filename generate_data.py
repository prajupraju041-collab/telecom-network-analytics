import csv
import random
from datetime import date, timedelta

# Number of telecom towers
NUM_TOWERS = 500

# Number of days of network data
NUM_DAYS = 90

random.seed(42)

cities = [
    "Bengaluru",
    "Tumakuru",
    "Mysuru",
    "Mangaluru",
    "Hubballi",
    "Belagavi",
    "Shivamogga",
    "Hassan"
]

tower_types = ["4G", "5G"]

failure_types = [
    "Hardware",
    "Power",
    "Congestion",
    "Backhaul",
    "Software"
]

severities = [
    "Low",
    "Medium",
    "High"
]

maintenance_types = [
    "Preventive",
    "Hardware Repair",
    "Software Update",
    "Power Repair",
    "Capacity Upgrade"
]

maintenance_status = [
    "Completed",
    "Pending"
]

# --------------------------------------------------
# CREATE TOWERS
# --------------------------------------------------

towers = []

for i in range(1, NUM_TOWERS + 1):

    tower_id = f"T{i:04d}"

    city = random.choice(cities)

    location = f"{city}_Area_{random.randint(1, 20)}"

    latitude = round(
        random.uniform(12.0, 15.5),
        6
    )

    longitude = round(
        random.uniform(74.5, 78.5),
        6
    )

    tower_type = random.choice(tower_types)

    towers.append({
        "tower_id": tower_id,
        "city": city,
        "location": location,
        "latitude": latitude,
        "longitude": longitude,
        "tower_type": tower_type
    })


# --------------------------------------------------
# CREATE DATA FOLDER
# --------------------------------------------------

import os

os.makedirs("data", exist_ok=True)


# --------------------------------------------------
# SAVE TOWERS
# --------------------------------------------------

with open(
    "data/towers.csv",
    "w",
    newline=""
) as file:

    fields = [
        "tower_id",
        "city",
        "location",
        "latitude",
        "longitude",
        "tower_type"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fields
    )

    writer.writeheader()
    writer.writerows(towers)


# --------------------------------------------------
# CREATE NETWORK PERFORMANCE DATA
# --------------------------------------------------

performance = []

start_date = date(2026, 1, 1)

for tower in towers:

    # Some towers are intentionally made
    # more problematic so we can identify
    # poor-performing towers using SQL.

    risky_tower = random.random() < 0.10

    for day in range(NUM_DAYS):

        current_date = (
            start_date +
            timedelta(days=day)
        )

        if risky_tower:

            total_calls = random.randint(
                12000,
                22000
            )

            traffic = random.uniform(
                75,
                100
            )

            drop_rate = random.uniform(
                0.025,
                0.06
            )

            downtime = random.randint(
                20,
                120
            )

        else:

            total_calls = random.randint(
                5000,
                18000
            )

            traffic = random.uniform(
                30,
                90
            )

            drop_rate = random.uniform(
                0.003,
                0.025
            )

            downtime = random.randint(
                0,
                60
            )

        # High network utilization
        # increases dropped calls.

        if traffic > 85:
            drop_rate += 0.01

        dropped_calls = int(
            total_calls * drop_rate
        )

        failed_connections = int(
            total_calls *
            random.uniform(
                0.001,
                0.01
            )
        )

        signal_strength = random.uniform(
            -105,
            -65
        )

        data_traffic = round(
            total_calls *
            random.uniform(
                0.05,
                0.15
            ),
            2
        )

        performance.append({

            "tower_id":
                tower["tower_id"],

            "date":
                current_date,

            "total_calls":
                total_calls,

            "dropped_calls":
                dropped_calls,

            "failed_connections":
                failed_connections,

            "data_traffic_gb":
                data_traffic,

            "avg_signal_strength":
                round(
                    signal_strength,
                    2
                ),

            "traffic_utilization":
                round(
                    traffic,
                    2
                ),

            "downtime_minutes":
                downtime
        })


# --------------------------------------------------
# SAVE NETWORK PERFORMANCE
# --------------------------------------------------

with open(
    "data/network_performance.csv",
    "w",
    newline=""
) as file:

    fields = [
        "tower_id",
        "date",
        "total_calls",
        "dropped_calls",
        "failed_connections",
        "data_traffic_gb",
        "avg_signal_strength",
        "traffic_utilization",
        "downtime_minutes"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fields
    )

    writer.writeheader()
    writer.writerows(performance)


# --------------------------------------------------
# CREATE FAILURE DATA
# --------------------------------------------------

failures = []

failure_id = 1

for tower in towers:

    number_of_failures = random.randint(
        0,
        8
    )

    for _ in range(number_of_failures):

        failure_date = (
            start_date +
            timedelta(
                days=random.randint(
                    0,
                    NUM_DAYS - 1
                )
            )
        )

        failures.append({

            "failure_id":
                f"F{failure_id:05d}",

            "tower_id":
                tower["tower_id"],

            "failure_date":
                failure_date,

            "failure_type":
                random.choice(
                    failure_types
                ),

            "severity":
                random.choice(
                    severities
                ),

            "duration_minutes":
                random.randint(
                    5,
                    180
                )
        })

        failure_id += 1


# --------------------------------------------------
# SAVE FAILURE DATA
# --------------------------------------------------

with open(
    "data/tower_failures.csv",
    "w",
    newline=""
) as file:

    fields = [
        "failure_id",
        "tower_id",
        "failure_date",
        "failure_type",
        "severity",
        "duration_minutes"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fields
    )

    writer.writeheader()
    writer.writerows(failures)


# --------------------------------------------------
# CREATE MAINTENANCE DATA
# --------------------------------------------------

maintenance = []

maintenance_id = 1

for tower in towers:

    if random.random() < 0.40:

        maintenance_date = (
            start_date +
            timedelta(
                days=random.randint(
                    0,
                    NUM_DAYS - 1
                )
            )
        )

        maintenance.append({

            "maintenance_id":
                f"M{maintenance_id:05d}",

            "tower_id":
                tower["tower_id"],

            "maintenance_date":
                maintenance_date,

            "maintenance_type":
                random.choice(
                    maintenance_types
                ),

            "cost":
                random.randint(
                    5000,
                    50000
                ),

            "status":
                random.choice(
                    maintenance_status
                )
        })

        maintenance_id += 1


# --------------------------------------------------
# SAVE MAINTENANCE DATA
# --------------------------------------------------

with open(
    "data/maintenance.csv",
    "w",
    newline=""
) as file:

    fields = [
        "maintenance_id",
        "tower_id",
        "maintenance_date",
        "maintenance_type",
        "cost",
        "status"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fields
    )

    writer.writeheader()
    writer.writerows(maintenance)


# --------------------------------------------------
# FINISHED
# --------------------------------------------------

print("--------------------------------")
print("Telecom dataset generated!")
print("--------------------------------")
print("Towers:", len(towers))
print("Performance records:", len(performance))
print("Failure records:", len(failures))
print("Maintenance records:", len(maintenance))
print("CSV files created successfully.")
