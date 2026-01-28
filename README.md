# Cost Reduction & Resource Allocation Strategy

## Overview
This project is a data-driven case study focused on identifying cost reduction opportunities and optimizing resource allocation across multiple operational teams. The analysis evaluates incident-level operational data to assess cost drivers, vendor risk, SLA exposure, and the financial impact of automation initiatives.

The goal is to simulate an executive-facing analysis that supports **cut vs. reinvest** decisions while maintaining service quality.

---

## Key Business Questions
- Which teams drive the highest operational costs?
- How do vendors compare in terms of cost, volume, and SLA risk?
- Where can automation generate the highest ROI without increasing service risk?
- Should leadership prioritize vendor consolidation or internal process automation?

---

## Data & Scale
- **1,000,000+ simulated incident records**
- Dimensions: Team, Vendor, Severity
- Measures: Incident Cost, Resolution Hours, SLA Breach
- Data generated and analyzed using Python, SQLite, SQL, Excel, and Tableau

---

## Analysis Highlights

### Team Cost Drivers
- Network Ops and Store Ops account for the majority of total incident costs
- Store Ops incidents are high-volume but lower cost per incident
- Network Ops incidents are lower volume but significantly higher cost per incident

### Vendor Risk & SLA Exposure
- Vendor A and Vendor B represent the highest total cost exposure
- Vendor B shows the highest SLA breach count, indicating operational risk
- Vendor C is lower cost and lower risk but supports fewer incidents

### Scenario A — Store Operations Automation
- Assumes a **30% reduction in resolution time** for Store Ops incidents
- Results:
  - ~398,000 hours saved annually
  - **~$11.2M in estimated annual labor savings**
- Automation provides large savings without increasing SLA risk

### Executive Recommendation
Prioritize **Store Operations automation** over vendor consolidation. Automation delivers the highest financial return while preserving service stability and reducing long-term operational risk.

---

## Tableau Dashboard
Interactive dashboard published on Tableau Public:

🔗 **Tableau Public Link**  
https://public.tableau.com/app/profile/nicolas.cuenca/viz/CostReductionResourceAllocationStrategy/Dashboard2

---

## Tech Stack
- SQL / SQLite
- Python
- Excel
- Tableau Public

---

## Files
- generate_data.py
- analysis.sql
- cost_reduction_analysis.xlsx
- README.md

---

## Resume Framing
Evaluated multi-team operational cost drivers using SQL and Tableau, identifying $11M+ in annual savings through automation while mitigating SLA risk.

---

## Author
Nicolas Cuenca