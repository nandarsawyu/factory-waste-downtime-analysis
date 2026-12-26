# Factory Waste & Downtime Analysis

Analysis of **26 weeks of simulated MES data** from a fruit juice factory (3 lines, 2 shifts, Monday–Friday) to find what drives downtime and waste, and what a Continuous Improvement plan would be worth.

The project follows the four levels of data analysis:

| Level | Question | What I did |
|---|---|---|
| **Descriptive** | What happened? | OEE (Availability × Performance × Quality), downtime and waste by line, shift and week |
| **Diagnostic** | Why did it happen? | Downtime Pareto of 4,044 stoppage events by reason code, line × reason heatmap, waste by reason |
| **Predictive** | What is likely to happen next? | Linear trend on filler jams and under/overfill waste, projected 4 weeks ahead |
| **Prescriptive** | What should we do about it? | Scenario: halve the top 3 downtime causes and half of under/overfill waste |

## Key results

- **Site OEE 71.0%** (L1 PET filling 64.6%, L2 carton filling 70.3%, L3 case packing 79.0%); OEE fell from 73.8% to 69.2% between the first and last 4 weeks.
- **3 causes = 63% of downtime:** changeover overrun (30%), filler jam (22%), material shortage (11%) — 717 of 1,143 hours.
- **Late shift** runs 3 OEE points below the early shift (69.5% vs 72.5%).
- **Under/overfill is the biggest waste reason** (36.5% of wasted units) and is trending up ~24% over the period, alongside filler jams (+51%) — pointing to filler wear.
- **CI plan scenario:** OEE 71.0% → **76.4% (+5.5 pts)**, downtime **−31%**, waste **−18%**, about 3.4m extra good units (~£671k at an illustrative £0.20 per unit) over 26 weeks.

## Recommendations
1. **Changeover overrun** – SMED workshop and a standard changeover SOP with a target time per product.
2. **Filler jam + under/overfill** – preventive maintenance on the L1/L2 fillers and a fill-weight calibration check at the start of each shift.
3. **Material shortage** – daily line-side stock check against the production plan with stores.
4. Review the late-shift handover and start-up routine.

## Charts
| | |
|---|---|
| ![](outputs/02_downtime_pareto.png) | ![](outputs/01_weekly_oee_waste.png) |
| ![](outputs/05_trend_forecast.png) | ![](outputs/06_sqcdp_board.png) |

## Repository structure
```
data/        shift_production.csv, downtime_events.csv, waste_events.csv (simulated)
src/         generate_data.py – recreates the dataset (seeded, reproducible)
notebooks/   factory_waste_downtime_analysis.ipynb – full analysis with outputs
outputs/     charts (PNG) and summary tables (CSV)
docs/        POWER_BI_GUIDE.md – data model, DAX measures and SQCDP report layout
powerbi/     FactoryWasteDowntime.pbip – Power BI project (open in Power BI Desktop, see HOW_TO_OPEN.md)
```

## How to run
```bash
pip install -r requirements.txt
python src/generate_data.py          # optional – data is already in /data
jupyter notebook notebooks/factory_waste_downtime_analysis.ipynb
```

## Tools
Python (pandas, NumPy, Matplotlib), Excel-ready CSVs, Power BI (DAX). Data quality checks reconcile downtime and waste events back to the shift records before analysis.

> **Note:** all data is simulated to resemble an MES / SCADA export. No real company data is used.
