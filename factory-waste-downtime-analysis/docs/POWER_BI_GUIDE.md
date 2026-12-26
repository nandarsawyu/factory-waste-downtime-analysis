# Power BI Build Guide – Factory Waste & Downtime Dashboard

## 1. Load the data
Get Data → Text/CSV → load `shift_production.csv`, `downtime_events.csv`, `waste_events.csv`.
In Power Query, set `date` to Date, all minute/unit columns to Whole Number.

Add a **ShiftKey** column to each table (Add Column → Custom Column):
```
= Text.From([date]) & "|" & [line] & "|" & [shift]
```

## 2. Model
- Create a Date table: `Date = CALENDAR(DATE(2026,6,1), DATE(2026,11,30))` with columns `Week = WEEKNUM([Date],2)`, `Month = FORMAT([Date],"mmm")`.
- Create `DimLine = DISTINCT(shift_production[line])` and `DimShift = DISTINCT(shift_production[shift])`.
- Relationships (one-to-many, single direction): Date[Date] → each table's `date`; DimLine[line] → each `line`; DimShift[shift] → each `shift`.

## 3. DAX measures
```DAX
Planned Min      = SUM ( shift_production[planned_min] )
Run Min          = SUM ( shift_production[run_min] )
Downtime Hrs     = SUM ( downtime_events[minutes] ) / 60
Total Units      = SUM ( shift_production[total_units] )
Waste Units      = SUM ( waste_events[units] )
Good Units       = [Total Units] - [Waste Units]
Ideal Units      = SUMX ( shift_production, shift_production[run_min] * shift_production[ideal_rate_per_min] )

Availability     = DIVIDE ( [Run Min], [Planned Min] )
Performance      = DIVIDE ( [Total Units], [Ideal Units] )
Quality          = DIVIDE ( [Good Units], [Total Units] )
OEE              = [Availability] * [Performance] * [Quality]
Waste %          = DIVIDE ( [Waste Units], [Total Units] )
Waste Value £    = [Waste Units] * 0.20

Downtime Share   = DIVIDE ( [Downtime Hrs], CALCULATE ( [Downtime Hrs], ALL ( downtime_events[reason] ) ) )
Cumulative Share =
VAR cur = [Downtime Hrs]
RETURN DIVIDE (
    CALCULATE ( [Downtime Hrs], FILTER ( ALL ( downtime_events[reason] ), [Downtime Hrs] >= cur ) ),
    CALCULATE ( [Downtime Hrs], ALL ( downtime_events[reason] ) ) )

OEE Prev Week    = CALCULATE ( [OEE], FILTER ( ALL ( 'Date' ), 'Date'[Week] = MAX ( 'Date'[Week] ) - 1 ) )
OEE vs Prev      = [OEE] - [OEE Prev Week]
```

## 4. Report pages
**Page 1 – SQCDP board**
- 5 cards: Safety (placeholder), Quality = `Waste %`, Cost = `Waste Value £`, Delivery = `OEE`, People (placeholder).
- Conditional formatting: green if `OEE vs Prev` ≥ 0, red if < 0.
- Slicers: Week, Line, Shift.

**Page 2 – Downtime Pareto**
- Line and clustered column chart: X = `reason` (sort by Downtime Hrs desc), columns = `Downtime Hrs`, line = `Cumulative Share`.
- Matrix: rows = reason, columns = line, values = Downtime Hrs (heatmap via background colour).

**Page 3 – OEE trend**
- Line chart: X = Week, values = OEE, Availability, Performance, Quality.
- Clustered bar: OEE by line and shift.

**Page 4 – Waste**
- Stacked bar: reason × line (Waste Units); line chart of weekly Waste %.

## 5. Copilot (optional)
With Copilot in Power BI enabled, ask it to "summarise the main drivers of downtime this week" to draft the narrative for the daily meeting — always check the numbers against the measures above.
