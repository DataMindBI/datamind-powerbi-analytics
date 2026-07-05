# DAX Measure Catalog — Northwind Property Group

**15 measures** across base aggregations, safe ratios, profitability, occupancy,
time intelligence, and unit economics.

Every measure below is written against the synthetic star schema in `../data/`.
Column names match the CSV headers **verbatim**. `dim_date[date_id]` is
**marked as the model's Date table** (Table tools → Mark as date table).

> Grain note: `dim_date` is a **contiguous daily calendar** (one row per day,
> 2024-01-01 → 2025-12-31, gap-free) marked as a date table on `date_id` — which
> is exactly what "Mark as date table" requires. The facts land at monthly grain
> (each row dated to the 1st of the month), but the daily spine is what lets the
> time-intelligence measures evaluate correctly: `DATESINPERIOD(..., -12, MONTH)`,
> `SAMEPERIODLASTYEAR`, `TOTALYTD`, and YoY all resolve idiomatically against a
> daily marked date table.

---

## Revenue

### Total Rent Billed
**Intent:** Gross rent invoiced to tenants across the selected period/properties. The base revenue measure everything else builds on.
```dax
Total Rent Billed = SUM ( fact_rent[rent_billed] )
```

### Total Rent Collected
**Intent:** Cash actually received. Compared against billed to expose leakage.
```dax
Total Rent Collected = SUM ( fact_rent[rent_collected] )
```

### Collection Rate %
**Intent:** Share of billed rent that was collected — a core landlord health KPI. `DIVIDE` guards against divide-by-zero.
```dax
Collection Rate % = DIVIDE ( [Total Rent Collected], [Total Rent Billed] )
```
*Format as Percentage.*

---

## Cost & Profitability

### Operating Expenses
**Intent:** Total operating spend (maintenance, tax, insurance, mgmt) from the expense fact.
```dax
Operating Expenses = SUM ( fact_expenses[amount] )
```

### NOI (Net Operating Income)
**Intent:** Collected rent minus operating expenses — the standard real-estate profitability measure. Uses collected (cash) rather than billed to reflect real economics.
```dax
NOI = [Total Rent Collected] - [Operating Expenses]
```

### NOI Margin %
**Intent:** NOI as a share of collected revenue — profitability efficiency.
```dax
NOI Margin % = DIVIDE ( [NOI], [Total Rent Collected] )
```
*Format as Percentage.*

---

## Capacity & Occupancy

### Total Units
**Intent:** Rentable unit capacity from the property dimension. A point-in-time capacity figure (does not multiply across months).
```dax
Total Units = SUM ( dim_property[units] )
```

### Occupied Units
**Intent:** Units generating rent in the period.
```dax
Occupied Units = SUM ( fact_rent[occupied_units] )
```

### Occupancy %
**Intent:** Occupied units over available capacity. Uses `SUMX` with `RELATED` so that capacity is counted **per fact row (per month)** — this keeps the ratio correct when the visual spans multiple months, unlike dividing by the flat `[Total Units]`.
```dax
Occupancy % =
DIVIDE (
    [Occupied Units],
    SUMX ( fact_rent, RELATED ( dim_property[units] ) )
)
```
*Format as Percentage.*

---

## Time Intelligence

### Revenue Rolling 12M
**Intent:** Trailing-twelve-months billed revenue — smooths seasonality for trend cards. `DATESINPERIOD` anchored on the latest visible date, stepping back 12 months.
```dax
Revenue Rolling 12M =
CALCULATE (
    [Total Rent Billed],
    DATESINPERIOD ( dim_date[date_id], MAX ( dim_date[date_id] ), -12, MONTH )
)
```

### Revenue PY *(helper)*
**Intent:** Same period last year — the comparison baseline for YoY.
```dax
Revenue PY =
CALCULATE ( [Total Rent Billed], SAMEPERIODLASTYEAR ( dim_date[date_id] ) )
```

### Revenue YoY %
**Intent:** Year-over-year growth of billed revenue. Feeds the trend/KPI card.
```dax
Revenue YoY % =
DIVIDE ( [Total Rent Billed] - [Revenue PY], [Revenue PY] )
```
*Format as Percentage.*

### Revenue YTD
**Intent:** Year-to-date billed revenue for the selected date context.
```dax
Revenue YTD = TOTALYTD ( [Total Rent Billed], dim_date[date_id] )
```

---

## Unit Economics

### Revenue per Unit
**Intent:** Billed revenue normalized by capacity — lets you compare properties of different sizes. Normalizes by **unit-months** (`SUMX`+`RELATED` over `fact_rent`), matching the numerator's period-cumulative grain. Dividing by the point-in-time `[Total Units]` instead would inflate the figure by roughly the number of months in context.
```dax
Revenue per Unit =
DIVIDE (
    [Total Rent Billed],
    SUMX ( fact_rent, RELATED ( dim_property[units] ) )
)
```

### NOI per Unit
**Intent:** Profitability normalized per unit — the truest cross-property comparison. Same unit-months denominator as `Revenue per Unit` so the ratio stays correct across any multi-month selection.
```dax
NOI per Unit =
DIVIDE (
    [NOI],
    SUMX ( fact_rent, RELATED ( dim_property[units] ) )
)
```

---

### Notes for whoever finishes the model in Desktop
- All measures are defined on the `fact_rent` table in the TMDL (`model/…/tables/fact_rent.tmdl`). They can be relocated to a dedicated `_Measures` table without changing behavior.
- Set the format strings called out above (Percentage / Currency) in the Measure tools ribbon.
- `Revenue PY` is a helper for `Revenue YoY %`; keep it or inline it.
