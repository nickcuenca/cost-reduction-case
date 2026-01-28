import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("incidents.db")

# Load full incident-level data
incidents_df = pd.read_sql("SELECT * FROM incidents", conn)

# Team-level aggregation
team_summary = pd.read_sql("""
SELECT
  team,
  COUNT(*) AS incident_volume,
  ROUND(AVG(incident_cost), 2) AS avg_cost_per_incident,
  ROUND(SUM(incident_cost), 2) AS total_cost
FROM incidents
GROUP BY team
ORDER BY total_cost DESC;
""", conn)

# Vendor-level risk summary
vendor_summary = pd.read_sql("""
SELECT
  vendor,
  COUNT(*) AS incidents,
  SUM(sla_breach) AS sla_breaches,
  ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
  ROUND(SUM(incident_cost), 2) AS total_cost
FROM incidents
GROUP BY vendor
ORDER BY sla_breaches DESC;
""", conn)

# Export to Excel
with pd.ExcelWriter("cost_reduction_analysis.xlsx", engine="xlsxwriter") as writer:
    incidents_df.to_excel(writer, sheet_name="Incidents_Raw", index=False)
    team_summary.to_excel(writer, sheet_name="Team_Cost_Summary", index=False)
    vendor_summary.to_excel(writer, sheet_name="Vendor_Risk_Summary", index=False)

conn.close()

print("Export complete: cost_reduction_analysis.xlsx")