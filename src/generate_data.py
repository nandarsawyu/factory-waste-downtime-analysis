"""Generate a realistic, simulated MES-style dataset for a fruit juice factory.

Three lines, two shifts a day, Monday-Friday, 26 weeks (1 Jun - 29 Nov 2026).
Outputs:
  data/shift_production.csv  - one row per line per shift (planned time, run time, output, waste)
  data/downtime_events.csv   - one row per stoppage (reason code, category, minutes)
  data/waste_events.csv      - one row per waste booking (reason, units)
All data is simulated for portfolio purposes; no real company data is used.
"""
import numpy as np, pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
OUT = Path(__file__).resolve().parents[1] / "data"; OUT.mkdir(exist_ok=True)

LINES = {  # ideal rate in units per minute
    "L1 PET Bottle Filling": 220,
    "L2 Carton Filling": 160,
    "L3 Case Packing": 40,
}
SHIFTS = {"Early (06:00-14:00)": 480, "Late (14:00-22:00)": 480}

# reason code: (category, events per shift (Poisson mean), mean minutes, line weights)
DOWNTIME = {
    "Changeover overrun":      ("Planned",   0.9, 28, (1.2, 1.0, 0.6)),
    "Filler jam":              ("Mechanical", 1.4, 14, (1.4, 1.1, 0.0)),
    "Labeller fault":          ("Mechanical", 1.0, 12, (1.5, 0.4, 0.0)),
    "Material shortage":       ("Supply",    0.35, 25, (1.0, 1.0, 1.0)),
    "Conveyor stoppage":       ("Mechanical", 0.6, 8,  (1.0, 1.0, 1.3)),
    "CIP cleaning overrun":    ("Planned",   0.25, 30, (1.0, 1.2, 0.0)),
    "Capper fault":            ("Mechanical", 0.45, 10, (1.3, 0.0, 0.0)),
    "Quality hold":            ("Quality",   0.12, 35, (1.0, 1.0, 0.5)),
    "Case erector fault":      ("Mechanical", 0.7, 9,  (0.0, 0.0, 1.6)),
    "Waiting for operator":    ("People",    0.3, 12, (1.0, 1.0, 1.0)),
}
WASTE = {  # reason: (mean % of output, line weights)
    "Underfill / overfill":    (0.70, (1.3, 1.0, 0.0)),
    "Label defect":            (0.45, (1.5, 0.3, 0.0)),
    "Start-up & changeover":   (0.55, (1.0, 1.2, 0.6)),
    "Damaged packaging":       (0.30, (0.6, 1.0, 1.5)),
    "Seal / cap defect":       (0.25, (1.2, 1.0, 0.0)),
}

days = pd.bdate_range("2026-06-01", "2026-11-27")
prod, dt, ws = [], [], []
eid = wid = 0
for day in days:
    week = int((day - days[0]).days // 7) + 1
    drift = 1 + 0.012 * week          # filler wear slowly worsens jams/underfill over the period
    for li, (line, rate) in enumerate(LINES.items()):
        for shift, planned in SHIFTS.items():
            late = shift.startswith("Late")
            down = 0
            for reason, (cat, lam, mins, w) in DOWNTIME.items():
                if w[li] == 0: continue
                m = lam * w[li] * (drift if reason in ("Filler jam", "Underfill / overfill") else 1) * (1.15 if late else 1)
                for _ in range(rng.poisson(m)):
                    d = max(2, round(rng.gamma(2.0, mins / 2.0)))
                    down += d; eid += 1
                    dt.append([eid, day.date(), week, line, shift, reason, cat, d])
            run = max(planned - down, 0)
            perf = np.clip(rng.normal(0.90 if not late else 0.88, 0.03), 0.75, 0.99)
            output = int(run * rate * perf)
            waste_total = 0
            for reason, (pct, w) in WASTE.items():
                if w[li] == 0: continue
                p = pct * w[li] / 100 * (drift if reason == "Underfill / overfill" else 1)
                units = int(rng.binomial(output, min(p * rng.lognormal(0, 0.25), 0.2))) if output else 0
                if units:
                    waste_total += units; wid += 1
                    ws.append([wid, day.date(), week, line, shift, reason, units])
            prod.append([day.date(), week, line, shift, planned, down, run, rate, output, waste_total, output - waste_total])

pd.DataFrame(prod, columns=["date", "week", "line", "shift", "planned_min", "downtime_min", "run_min",
                            "ideal_rate_per_min", "total_units", "waste_units", "good_units"]).to_csv(OUT / "shift_production.csv", index=False)
pd.DataFrame(dt, columns=["event_id", "date", "week", "line", "shift", "reason", "category", "minutes"]).to_csv(OUT / "downtime_events.csv", index=False)
pd.DataFrame(ws, columns=["waste_id", "date", "week", "line", "shift", "reason", "units"]).to_csv(OUT / "waste_events.csv", index=False)
print(f"{len(prod)} shift rows, {len(dt)} downtime events, {len(ws)} waste bookings")
