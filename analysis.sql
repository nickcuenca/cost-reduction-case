-- 2) Vendor risk
SELECT
  vendor,
  COUNT(*) AS incidents,
  SUM(sla_breach) AS sla_breaches,
  ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
  ROUND(SUM(incident_cost), 2) AS total_cost
FROM incidents
GROUP BY vendor
ORDER BY sla_breaches DESC;

-- 3) High severity summary
SELECT
  COUNT(*) AS high_severity_incidents,
  ROUND(AVG(incident_cost), 2) AS avg_high_severity_cost
FROM incidents
WHERE severity = 'High';

-- 4) Scenario: Store Ops automation (30% resolution reduction)
SELECT
  ROUND(SUM(resolution_hours) * 0.30, 2) AS hours_saved,
  ROUND(SUM(resolution_hours) * 0.30 * 28, 2) AS estimated_labor_savings
FROM incidents
WHERE team = 'Store Ops';


-- Team efficiency & cost drivers
SELECT
  team,
  COUNT(*) AS incident_volume,
  ROUND(AVG(incident_cost), 2) AS avg_cost_per_incident,
  ROUND(SUM(incident_cost), 2) AS total_cost,
  ROUND(100.0 * SUM(incident_cost) / (SELECT SUM(incident_cost) FROM incidents), 2) AS pct_of_total_cost
FROM incidents
GROUP BY team
ORDER BY total_cost DESC;

-- Option A: Reduce Vendor C usage by 20%
SELECT
  ROUND(SUM(incident_cost) * 0.20, 2) AS estimated_savings
FROM incidents
WHERE vendor = 'Vendor C';

-- Option B: Store Ops automation (30% resolution reduction)
SELECT
  ROUND(SUM(resolution_hours) * 0.30, 2) AS hours_saved,
  ROUND(SUM(resolution_hours) * 0.30 * 28, 2) AS estimated_labor_savings
FROM incidents
WHERE team = 'Store Ops';