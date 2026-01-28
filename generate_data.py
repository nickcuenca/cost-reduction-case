import sqlite3
import random
from pathlib import Path

DB_PATH = Path("incidents.db")
N_ROWS = 1_000_000  # 1 million

TEAMS = ["Store Ops", "IT Support", "Network Ops", "Finance Ops"]
TEAM_WEIGHTS = [0.50, 0.20, 0.20, 0.10]  # matches excel distribution

SEVERITIES = ["Low", "Medium", "High"]
SEV_WEIGHTS = [0.25, 0.50, 0.25]

# Simple SLA thresholds (hours) by severity
SLA_THRESHOLDS = {"Low": 4.0, "Medium": 6.0, "High": 8.0}

def choose_team() -> str:
    return random.choices(TEAMS, weights=TEAM_WEIGHTS, k=1)[0]

def choose_severity() -> str:
    return random.choices(SEVERITIES, weights=SEV_WEIGHTS, k=1)[0]

def choose_vendor(severity: str) -> str:
    # Your model logic: High -> Vendor A dominates; Medium -> Vendor B; Low -> Vendor C mostly
    if severity == "High":
        return "Vendor A"
    if severity == "Medium":
        return random.choices(["Vendor B", "Vendor A"], weights=[0.85, 0.15], k=1)[0]
    # Low
    return random.choices(["Vendor C", "Vendor B"], weights=[0.70, 0.30], k=1)[0]

def resolution_hours(team: str, severity: str) -> float:
    # Roughly match: Store Ops faster, Network Ops slower, severity increases time
    base_by_team = {
        "Store Ops": 2.8,
        "IT Support": 3.4,
        "Network Ops": 8.0,
        "Finance Ops": 4.6,
    }
    sev_multiplier = {"Low": 0.6, "Medium": 1.0, "High": 1.2}
    noise = random.gauss(mu=0.0, sigma=0.6)  # mild randomness
    hrs = base_by_team[team] * sev_multiplier[severity] + noise
    return max(0.3, round(hrs, 1))

def incident_cost(team: str, severity: str, vendor: str) -> float:
    # Cost is higher for Network Ops + High severity + Vendor A
    base_by_team = {
        "Store Ops": 220,
        "IT Support": 280,
        "Network Ops": 900,
        "Finance Ops": 360,
    }
    sev_add = {"Low": -80, "Medium": 0, "High": 180}
    vendor_add = {"Vendor A": 120, "Vendor B": 40, "Vendor C": -60}
    noise = random.gauss(mu=0.0, sigma=55.0)
    cost = base_by_team[team] + sev_add[severity] + vendor_add[vendor] + noise
    return max(50.0, round(cost, 0))

def sla_breach_flag(severity: str, hours: float) -> int:
    return 1 if hours > SLA_THRESHOLDS[severity] else 0

def main():
    if DB_PATH.exists():
        DB_PATH.unlink()  # overwrite for clean runs

    conn = sqlite3.connect(DB_PATH.as_posix())
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE incidents (
        incident_id INTEGER,
        team TEXT,
        vendor TEXT,
        severity TEXT,
        resolution_hours REAL,
        incident_cost REAL,
        sla_breach INTEGER
    );
    """)

    cur.execute("PRAGMA journal_mode=WAL;")
    cur.execute("PRAGMA synchronous=NORMAL;")

    batch = []
    batch_size = 10_000

    for i in range(1, N_ROWS + 1):
        team = choose_team()
        severity = choose_severity()
        vendor = choose_vendor(severity)
        hrs = resolution_hours(team, severity)
        cost = incident_cost(team, severity, vendor)
        breach = sla_breach_flag(severity, hrs)

        batch.append((i, team, vendor, severity, hrs, cost, breach))

        if len(batch) >= batch_size:
            cur.executemany(
                "INSERT INTO incidents VALUES (?, ?, ?, ?, ?, ?, ?);",
                batch
            )
            conn.commit()
            batch.clear()

            if i % 100_000 == 0:
                print(f"Inserted {i:,} rows...")

    if batch:
        cur.executemany("INSERT INTO incidents VALUES (?, ?, ?, ?, ?, ?, ?);", batch)
        conn.commit()

    # Helpful indexes for fast queries
    cur.execute("CREATE INDEX idx_team ON incidents(team);")
    cur.execute("CREATE INDEX idx_vendor ON incidents(vendor);")
    cur.execute("CREATE INDEX idx_severity ON incidents(severity);")
    conn.commit()

    conn.close()
    print("Done! Created incidents.db with 1,000,000 rows.")

if __name__ == "__main__":
    main()