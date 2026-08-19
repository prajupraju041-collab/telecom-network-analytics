import sqlite3

# Connect to database
connection = sqlite3.connect("telecom.db")
cursor = connection.cursor()

print("====================================")
print("TELECOM NETWORK ANALYTICS")
print("====================================")

# --------------------------------------------------
# 1. Total towers
# --------------------------------------------------

cursor.execute("SELECT COUNT(*) FROM towers")
total_towers = cursor.fetchone()[0]

print("\nTotal Towers:", total_towers)

# --------------------------------------------------
# 2. Total performance records
# --------------------------------------------------

cursor.execute("SELECT COUNT(*) FROM network_performance")
total_performance = cursor.fetchone()[0]

print("Performance Records:", total_performance)

# --------------------------------------------------
# 3. Total failures
# --------------------------------------------------

cursor.execute("SELECT COUNT(*) FROM tower_failures")
total_failures = cursor.fetchone()[0]

print("Failure Records:", total_failures)

# --------------------------------------------------
# 4. Total maintenance records
# --------------------------------------------------

cursor.execute("SELECT COUNT(*) FROM maintenance")
total_maintenance = cursor.fetchone()[0]

print("Maintenance Records:", total_maintenance)

# --------------------------------------------------
# 5. Top 10 towers by downtime
# --------------------------------------------------

print("\n====================================")
print("TOP 10 TOWERS BY DOWNTIME")
print("====================================")

cursor.execute("""
SELECT
    tower_id,
    SUM(downtime_minutes) AS total_downtime
FROM network_performance
GROUP BY tower_id
ORDER BY total_downtime DESC
LIMIT 10
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1], "minutes")

# --------------------------------------------------
# 6. Top 10 towers by dropped calls
# --------------------------------------------------

print("\n====================================")
print("TOP 10 TOWERS BY DROPPED CALLS")
print("====================================")

cursor.execute("""
SELECT
    tower_id,
    SUM(dropped_calls) AS total_dropped_calls
FROM network_performance
GROUP BY tower_id
ORDER BY total_dropped_calls DESC
LIMIT 10
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1], "dropped calls")

# --------------------------------------------------
# 7. Failure types
# --------------------------------------------------

print("\n====================================")
print("FAILURE TYPES")
print("====================================")

cursor.execute("""
SELECT
    failure_type,
    COUNT(*) AS total_failures
FROM tower_failures
GROUP BY failure_type
ORDER BY total_failures DESC
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# --------------------------------------------------
# 8. Failure severity
# --------------------------------------------------

print("\n====================================")
print("FAILURES BY SEVERITY")
print("====================================")

cursor.execute("""
SELECT
    severity,
    COUNT(*) AS total_failures
FROM tower_failures
GROUP BY severity
ORDER BY total_failures DESC
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# --------------------------------------------------
# 9. Maintenance cost
# --------------------------------------------------

print("\n====================================")
print("MAINTENANCE COST")
print("====================================")

cursor.execute("""
SELECT
    SUM(cost)
FROM maintenance
""")

total_cost = cursor.fetchone()[0]

print("Total Maintenance Cost:", total_cost)

# --------------------------------------------------
# 10. Top towers by maintenance cost
# --------------------------------------------------

print("\n====================================")
print("TOP 10 TOWERS BY MAINTENANCE COST")
print("====================================")

cursor.execute("""
SELECT
    tower_id,
    SUM(cost) AS total_cost
FROM maintenance
GROUP BY tower_id
ORDER BY total_cost DESC
LIMIT 10
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# --------------------------------------------------
# CLOSE DATABASE
# --------------------------------------------------

connection.close()

print("\n====================================")
print("ANALYSIS COMPLETED")
print("====================================")