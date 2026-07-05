# Semantic model (PBIP / TMDL) — Northwind Property Group

This folder is a **Power BI Project (PBIP)** saved in **TMDL** (Tabular Model
Definition Language) — the human-readable, source-control-friendly text format
for Power BI semantic models. It is model-as-code: no binary `.pbix`.

## Layout

```
model/
├── NorthwindPropertyGroup.pbip                 # project pointer (open THIS in Desktop)
├── NorthwindPropertyGroup.SemanticModel/
│   ├── definition.pbism                        # semantic-model item manifest
│   └── definition/
│       ├── model.tmdl                          # model-level props + table refs
│       ├── database.tmdl                       # compatibility level
│       ├── relationships.tmdl                  # 5 star-schema relationships
│       ├── expressions.tmdl                    # DataFolder path parameter
│       └── tables/
│           ├── dim_property.tmdl
│           ├── dim_tenant.tmdl
│           ├── dim_date.tmdl                    # mark as date table in Desktop
│           ├── fact_rent.tmdl                  # + all measures live here
│           └── fact_expenses.tmdl
└── NorthwindPropertyGroup.Report/
    ├── definition.pbir                         # binds report -> semantic model
    └── PLACEHOLDER.md                           # report visuals authored in Desktop
```

## How to open

1. Install **Power BI Desktop** and enable **File → Options → Preview features →
   *Store semantic model using TMDL format***.
2. Open `NorthwindPropertyGroup.pbip`.
3. Set the **`DataFolder`** parameter (Transform data → Manage parameters) to the
   absolute path of this repo's `data/` folder, then **Refresh**.
4. Select `dim_date` → **Table tools → Mark as date table** on `[date_id]`.

Full walkthrough (including building the four core visuals and capturing
screenshots) is in [`../GUIDE.md`](../GUIDE.md).

## What to double-check in Desktop

This TMDL was authored by hand to be **structurally faithful and readable**; it
was **not** round-tripped through Power BI Desktop, so verify these on first open:

- **`compatibilityLevel`** (`database.tmdl` = 1567) and the `definition.pbism`
  `version` — Desktop may upgrade/rewrite these to match your installed build.
  If it refuses to open, let Desktop create a fresh PBIP and paste the tables in
  via **TMDL view**.
- **`DataFolder` parameter** resolves and all five tables refresh from the CSVs.
- **Relationships** materialize as many-to-one, single-direction (dimension →
  fact). Confirm no relationship defaulted to both-directions.
- **Mark-as-date-table** is applied (not encoded in TMDL here) so the
  time-intelligence measures (`Revenue Rolling 12M`, `Revenue YoY %`,
  `Revenue YTD`) evaluate.
- **Format strings** on the measures render as intended (currency / percent).
