import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# CONNECT TO DATABASE
# --------------------------------------------------

connection = sqlite3.connect("telecom.db")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

towers = pd.read_sql_query(
    "SELECT * FROM towers",
    connection
)

performance = pd.read_sql_query(
    "SELECT * FROM network_performance",
    connection
)

failures = pd.read_sql_query(
    "SELECT * FROM tower_failures",
    connection
)

maintenance = pd.read_sql_query(
    "SELECT * FROM maintenance",
    connection
)

connection.close()

# --------------------------------------------------
# DASHBOARD SUMMARY
# --------------------------------------------------

print()
print("=" * 60)
print("          TELECOM NETWORK ANALYTICS DASHBOARD")
print("=" * 60)

print()
print("NETWORK SUMMARY")
print("-" * 60)

print(f"Total Towers       : {len(towers)}")
print(f"Performance Records: {len(performance)}")
print(f"Failure Records    : {len(failures)}")
print(f"Maintenance Records: {len(maintenance)}")

print()
print("MAINTENANCE")
print("-" * 60)

total_cost = maintenance["cost"].sum()

print(f"Total Maintenance Cost: {total_cost:,.2f}")

print()
print("FAILURES BY SEVERITY")
print("-" * 60)

severity_counts = failures["severity"].value_counts()

for severity, count in severity_counts.items():
    print(f"{severity:<10}: {count}")

# --------------------------------------------------
# CHART 1 - FAILURE SEVERITY
# --------------------------------------------------

plt.figure(figsize=(8, 5))

severity_counts.plot(
    kind="bar"
)

plt.title("Failures by Severity")
plt.xlabel("Severity")
plt.ylabel("Number of Failures")

plt.tight_layout()
plt.show()

# --------------------------------------------------
# CHART 2 - MAINTENANCE COST BY TOWER
# --------------------------------------------------

maintenance_by_tower = (
    maintenance
    .groupby("tower_id")["cost"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))

maintenance_by_tower.plot(
    kind="bar"
)

plt.title("Top 10 Towers by Maintenance Cost")
plt.xlabel("Tower ID")
plt.ylabel("Maintenance Cost")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# --------------------------------------------------
# CHART 3 - FAILURE TYPES
# --------------------------------------------------

failure_types = failures["failure_type"].value_counts()

plt.figure(figsize=(8, 5))

failure_types.plot(
    kind="bar"
)

plt.title("Failures by Type")
plt.xlabel("Failure Type")
plt.ylabel("Number of Failures")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# --------------------------------------------------
# CHART 4 - MAINTENANCE STATUS
# --------------------------------------------------

maintenance_status = maintenance["status"].value_counts()

plt.figure(figsize=(7, 5))

maintenance_status.plot(
    kind="bar"
)

plt.title("Maintenance Status")
plt.xlabel("Status")
plt.ylabel("Number of Maintenance Records")

plt.tight_layout()
plt.show()

print()
print("=" * 60)
print("             DASHBOARD COMPLETED")
print("=" * 60)