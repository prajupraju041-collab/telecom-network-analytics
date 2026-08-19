# Telecom Network Analytics

A Python and SQLite project for generating, storing, querying, and visualizing telecom network data. The project models tower locations, daily network performance, tower failures, and maintenance activity.

## Features

- Generates reproducible synthetic telecom data for towers across Karnataka.
- Stores CSV data in a local SQLite database.
- Calculates network summaries using SQL.
- Reports towers with the highest downtime, dropped calls, and maintenance cost.
- Summarizes failures by type and severity.
- Displays charts for failure severity, failure type, maintenance status, and maintenance cost by tower.

## Project Structure

```text
telecom-network-analytics/
├── analysis.py                 # SQL-based network analysis in the terminal
├── create_database.py          # Rebuilds telecom.db from CSV files
├── dashboard.py                # Prints summaries and opens Matplotlib charts
├── generate_data.py            # Generates synthetic CSV datasets
├── telecom.db                  # SQLite database created from the CSV files
└── data/
    ├── maintenance.csv         # Maintenance records
    ├── network_performance.csv # Daily tower performance records
    ├── test_chart.py            # Small standalone Matplotlib chart test
    ├── tower_failures.csv      # Tower failure records
    └── towers.csv              # Tower metadata and coordinates
```

## Requirements

- Python 3.9 or newer
- `pandas`
- `matplotlib`

The standard library modules used by the project, including `sqlite3`, `csv`, `random`, and `datetime`, require no separate installation.

## Setup

From the project directory, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the external dependencies:

```bash
python -m pip install pandas matplotlib
```

## Usage

Run commands from the project root so the relative paths to `data/` and `telecom.db` resolve correctly.

### 1. Generate or refresh the CSV data

```bash
python generate_data.py
```

This overwrites the four CSV files in `data/`. The generator uses a fixed random seed, creates 500 towers, and generates 90 days of performance data per tower.

### 2. Build the SQLite database

```bash
python create_database.py
```

This drops and recreates the following tables in `telecom.db`:

- `towers`
- `network_performance`
- `tower_failures`
- `maintenance`

The script imports the CSV files and prints the number of inserted records.

### 3. Run the SQL analysis

```bash
python analysis.py
```

The analysis reports:

- Total towers and records in each dataset
- Top 10 towers by total downtime
- Top 10 towers by dropped calls
- Failure counts by failure type
- Failure counts by severity
- Total maintenance cost
- Top 10 towers by maintenance cost

### 4. Open the dashboard charts

```bash
python dashboard.py
```

The dashboard prints a network summary and opens four Matplotlib windows. Close each chart window to continue to the next chart when running in a desktop environment.

### Optional chart smoke test

```bash
python data/test_chart.py
```

## Database Schema

### `towers`

| Column | Description |
| --- | --- |
| `tower_id` | Unique tower identifier, such as `T0001` |
| `city` | City where the tower is located |
| `location` | Generated area name |
| `latitude` | Tower latitude |
| `longitude` | Tower longitude |
| `tower_type` | `4G` or `5G` |

### `network_performance`

| Column | Description |
| --- | --- |
| `record_id` | Auto-incrementing record identifier |
| `tower_id` | Associated tower |
| `date` | Performance date |
| `total_calls` | Total calls handled |
| `dropped_calls` | Dropped calls |
| `failed_connections` | Failed connection attempts |
| `data_traffic_gb` | Data traffic in gigabytes |
| `avg_signal_strength` | Average signal strength |
| `traffic_utilization` | Traffic utilization percentage |
| `downtime_minutes` | Downtime in minutes |

### `tower_failures`

| Column | Description |
| --- | --- |
| `failure_id` | Unique failure identifier |
| `tower_id` | Associated tower |
| `failure_date` | Failure date |
| `failure_type` | Hardware, Power, Congestion, Backhaul, or Software |
| `severity` | Low, Medium, or High |
| `duration_minutes` | Failure duration in minutes |

### `maintenance`

| Column | Description |
| --- | --- |
| `maintenance_id` | Unique maintenance identifier |
| `tower_id` | Associated tower |
| `maintenance_date` | Maintenance date |
| `maintenance_type` | Type of maintenance performed |
| `cost` | Maintenance cost |
| `status` | `Completed` or `Pending` |

## Current Dataset

The included CSV files contain:

| Dataset | Records |
| --- | ---: |
| Towers | 500 |
| Network performance | 45,000 |
| Tower failures | 1,830 |
| Maintenance | 203 |

The generated dates cover 1 January 2026 through 31 March 2026. Because the generator uses `random.seed(42)`, regenerating the data produces the same dataset unless the generator is changed.

## Notes

- `create_database.py` rebuilds the database from the CSV files every time it runs, so any direct database changes will be discarded.
- `dashboard.py` is a desktop Matplotlib dashboard rather than a web application.
- The scripts use relative paths; run them from the repository root.
- `telecom.db` is a generated SQLite artifact. Recreate it at any time with `python create_database.py`.

## License

No license has been specified for this project.