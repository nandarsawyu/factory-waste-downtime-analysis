# Open the Power BI dashboard (Windows)

1. **Unzip** the project so the data sits at
   `C:\factory-waste-downtime-analysis\data\`
   (or anywhere else — see step 4).
2. Install **Power BI Desktop** (free, Microsoft Store) if you don't have it.
3. Double-click `powerbi\FactoryWasteDowntime.pbip`.
   - If it won't open: **File → Options and settings → Options → Preview features →** tick
     **"Power BI Project (.pbip) save option"**, restart Power BI Desktop and try again.
4. If you unzipped somewhere else: **Home → Transform data → Edit parameters →** set
   `DataFolder` to your data folder path, ending with `\`
   (e.g. `C:\Users\you\Downloads\factory-waste-downtime-analysis\data\`). Click **Apply changes**.
5. Click **Refresh**. The Overview page shows OEE, downtime, waste % and waste value cards,
   a downtime Pareto by reason, weekly OEE trend, OEE by line, and Line / Shift slicers.
6. **File → Save as → Power BI file (.pbix)** to get a normal .pbix you can upload to GitHub.

The model already contains the relationships (Date, DimLine, DimShift) and all DAX measures
(OEE, Availability, Performance, Quality, Waste %, Downtime Share, Cumulative Share, OEE vs Prev).
To add more pages, follow `docs/POWER_BI_GUIDE.md`.
