import sqlite3
import csv

# ============================================================
# DATABASE
# ============================================================

connection = sqlite3.connect("telecom.db")
cursor = connection.cursor()

# Remove old tables so we always start with the correct structure
cursor.execute("DROP TABLE IF EXISTS maintenance")
cursor.execute("DROP TABLE IF EXISTS tower_failures")
cursor.execute("DROP TABLE IF EXISTS network_performance")
cursor.execute("DROP TABLE IF EXISTS towers")

# ============================================================
# TOWERS TABLE
# CSV:
# tower_id,city,location,latitude,longitude,tower_type
# ============================================================

cursor.execute("""
CREATE TABLE towers (
    tower_id TEXT PRIMARY KEY,
    city TEXT,
    location TEXT,
    latitude REAL,
    longitude REAL,
    tower_type TEXT
)
""")

# ============================================================
# NETWORK PERFORMANCE TABLE
# CSV:
# tower_id,date,total_calls,dropped_calls,failed_connections,
# data_traffic_gb,avg_signal_strength,traffic_utilization,
# downtime_minutes
# ============================================================

cursor.execute("""
CREATE TABLE network_performance (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    tower_id TEXT,
    date TEXT,
    total_calls INTEGER,
    dropped_calls INTEGER,
    failed_connections INTEGER,
    data_traffic_gb REAL,
    avg_signal_strength REAL,
    traffic_utilization REAL,
    downtime_minutes INTEGER
)
""")

# ============================================================
# TOWER FAILURES TABLE
# CSV:
# failure_id,tower_id,failure_date,failure_type,severity,duration_minutes
# ============================================================

cursor.execute("""
CREATE TABLE tower_failures (
    failure_id TEXT PRIMARY KEY,
    tower_id TEXT,
    failure_date TEXT,
    failure_type TEXT,
    severity TEXT,
    duration_minutes INTEGER
)
""")

# ============================================================
# MAINTENANCE TABLE
# CSV:
# maintenance_id,tower_id,maintenance_date,maintenance_type,cost,status
# ============================================================

cursor.execute("""
CREATE TABLE maintenance (
    maintenance_id TEXT PRIMARY KEY,
    tower_id TEXT,
    maintenance_date TEXT,
    maintenance_type TEXT,
    cost REAL,
    status TEXT
)
""")

print("Tables created successfully.")

# ============================================================
# LOAD TOWERS
# ============================================================

with open(
    "data/towers.csv",
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT INTO towers (
            tower_id,
            city,
            location,
            latitude,
            longitude,
            tower_type
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["tower_id"],
            row["city"],
            row["location"],
            float(row["latitude"]),
            float(row["longitude"]),
            row["tower_type"]
        ))

print("Tower data loaded.")

# ============================================================
# LOAD NETWORK PERFORMANCE
# ============================================================

with open(
    "data/network_performance.csv",
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT INTO network_performance (
            tower_id,
            date,
            total_calls,
            dropped_calls,
            failed_connections,
            data_traffic_gb,
            avg_signal_strength,
            traffic_utilization,
            downtime_minutes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row["tower_id"],
            row["date"],
            int(row["total_calls"]),
            int(row["dropped_calls"]),
            int(row["failed_connections"]),
            float(row["data_traffic_gb"]),
            float(row["avg_signal_strength"]),
            float(row["traffic_utilization"]),
            int(row["downtime_minutes"])
        ))

print("Performance data loaded.")

# ============================================================
# LOAD TOWER FAILURES
# ============================================================

with open(
    "data/tower_failures.csv",
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT INTO tower_failures (
            failure_id,
            tower_id,
            failure_date,
            failure_type,
            severity,
            duration_minutes
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["failure_id"],
            row["tower_id"],
            row["failure_date"],
            row["failure_type"],
            row["severity"],
            int(row["duration_minutes"])
        ))

print("Failure data loaded.")

# ============================================================
# LOAD MAINTENANCE
# ============================================================

with open(
    "data/maintenance.csv",
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT INTO maintenance (
            maintenance_id,
            tower_id,
            maintenance_date,
            maintenance_type,
            cost,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["maintenance_id"],
            row["tower_id"],
            row["maintenance_date"],
            row["maintenance_type"],
            float(row["cost"]),
            row["status"]
        ))

print("Maintenance data loaded.")

# ============================================================
# SAVE
# ============================================================

connection.commit()

# ============================================================
# CHECK RECORD COUNTS
# ============================================================

cursor.execute("SELECT COUNT(*) FROM towers")
tower_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM network_performance")
performance_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM tower_failures")
failure_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM maintenance")
maintenance_count = cursor.fetchone()[0]

# ============================================================
# CLOSE
# ============================================================

connection.close()

# ============================================================
# FINAL RESULT
# ============================================================

print("----------------------------------------")
print("DATABASE CREATED SUCCESSFULLY!")
print("----------------------------------------")
print("Towers:", tower_count)
print("Performance records:", performance_count)
print("Failure records:", failure_count)
print("Maintenance records:", maintenance_count)
print("----------------------------------------")
print("Database: telecom.db")
print("----------------------------------------")