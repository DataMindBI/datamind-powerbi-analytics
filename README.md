# DataMind Power BI Portfolio

All examples use fictional data. They demonstrate how reports are built and checked; they are not client results.

1. **[Contract Labor & Level of Effort](examples/program-delivery/)** — Native Power BI report. Trace authorized hours, direct labor cost and eligible billing to individual records. Start here for program-controls or government-contracting work.
2. **[Cedarline Security Learning](examples/cedarline-security-learning/)** — Open the browser demos for enterprise trends and individual training progress. The public demo is not a live access-control test.
3. **[Alderline Commission Review](examples/alderline-fabric-pilot/)** — Inspect commission allocation, territory mapping and invoices that need review in a browser demo. The public example does not establish hosted Fabric deployment.

For the original property analytics model, continue below. For client work, see [DataMind’s Power BI Reliability Diagnostic](https://datamindbi.com/audit).

---

# Northwind Property Group — Power BI Property Analytics

A Power BI **semantic model as code** (PBIP/TMDL) + a documented DAX measure
library + a finishing guide. A star-schema data model, 15 documented DAX
measures, and a Power BI Project expressed entirely as TMDL text — all driven by
100% synthetic data. The report visuals are built in Power BI Desktop by
following [`GUIDE.md`](GUIDE.md); this repo ships the model and logic, not a
rendered `.pbix`.

> Portfolio showcase by **DataMind Consulting**. Everything here is fictional:
> "Northwind Property Group" is an invented company and every row of data is
> randomly generated (see [How this repo works](#how-this-repo-works)).

---

## What this demonstrates

- **Dimensional modeling** — a clean Kimball-style star schema (2 facts, 3
  dimensions) with a dedicated date dimension.
- **DAX fluency** — 15 measures across base aggregations, safe ratios,
  profitability, occupancy, time intelligence (rolling-12, YoY, YTD), and
  unit economics.
- **Model-as-code** — the whole semantic model expressed in **TMDL** text, so it
  diffs and reviews like source code instead of a binary `.pbix`.

> **What ships here:** the semantic model (TMDL), the DAX library, the synthetic
> data, and a finishing guide. The report visuals are built in Power BI Desktop from
> the data + measures per [`GUIDE.md`](GUIDE.md) (Save-As produces a Desktop-native
> `.pbip`); screenshots are added after that last mile.

---

## Star schema

```mermaid
erDiagram
    dim_date     ||--o{ fact_rent     : date_id
    dim_date     ||--o{ fact_expenses : date_id
    dim_property ||--o{ fact_rent     : property_id
    dim_property ||--o{ fact_expenses : property_id
    dim_property ||--o{ dim_tenant    : property_id

    dim_date {
        date   date_id PK
        int    year
        int    quarter
        int    month
        string month_name
        int    day
    }
    dim_property {
        int    property_id PK
        string property_name
        int    units
        string city
        string state
        date   acquired
    }
    dim_tenant {
        int    tenant_id PK
        string tenant_name
        int    property_id FK
    }
    fact_rent {
        date   date_id FK
        int    property_id FK
        double rent_billed
        double rent_collected
        int    occupied_units
    }
    fact_expenses {
        date   date_id FK
        int    property_id FK
        string category
        double amount
    }
```

All relationships are **many-to-one, single cross-filter** (dimension filters
fact). `dim_date` is a contiguous daily calendar (731 rows, 2024-01-01 →
2025-12-31) marked as the model's date table on `date_id`; the facts join at
monthly grain (each row dated to the 1st of the month).

---

## Measure catalog

| Measure | Intent |
|---|---|
| **Total Rent Billed** | Gross rent invoiced — the base revenue measure |
| **Total Rent Collected** | Cash actually received |
| **Collection Rate %** | Collected ÷ billed — landlord health KPI |
| **Operating Expenses** | Total operating spend from the expense fact |
| **NOI** | Net Operating Income = collected rent − operating expenses |
| **NOI Margin %** | NOI as a share of collected revenue |
| **Total Units** | Rentable unit capacity (point-in-time) |
| **Occupied Units** | Units generating rent in the period |
| **Occupancy %** | Occupied ÷ per-month capacity (range-correct via `SUMX`+`RELATED`) |
| **Revenue Rolling 12M** | Trailing-twelve-months billed revenue |
| **Revenue PY** | Same period last year (helper for YoY) |
| **Revenue YoY %** | Year-over-year revenue growth |
| **Revenue YTD** | Year-to-date billed revenue |
| **Revenue per Unit** | Billed revenue normalized by capacity |
| **NOI per Unit** | Profitability normalized per unit |

Full DAX + notes: [`dax/measures.md`](dax/measures.md) ·
raw definitions: [`dax/measures.dax`](dax/measures.dax)

---

## Repo structure

```
datamind-powerbi-analytics/
├── data/            # 5 synthetic CSVs (star-schema tables)
├── dax/             # measures.dax (raw) + measures.md (documented catalog)
├── model/           # semantic model as TMDL code (open in Tabular Editor / read as source)
├── screenshots/     # visuals exported from Desktop (added by finishing the model)
├── GUIDE.md         # step-by-step: open, model, build 4 visuals, screenshot
└── README.md
```

---

## How this repo works

This repo ships the **model and logic as code** — the parts that demonstrate
engineering skill and review cleanly in Git:

- ✅ **Synthetic data** (`data/*.csv`) — deterministic (fixed-seed) synthetic values; no real data.
- ✅ **DAX measure library** (`dax/`) — correct, idiomatic, documented.
- ✅ **Semantic model as TMDL** (`model/`) — tables, types, relationships, measures.

It does **not** ship a binary `.pbix` or rendered dashboards, because those are
authored interactively in **Power BI Desktop** (a Windows GUI app). The last
mile — load the CSVs, add the measures, build the visuals, and export
screenshots — is documented step-by-step in [`GUIDE.md`](GUIDE.md).

### Visuals

Produced in Power BI Desktop from this model; screenshots land in
[`screenshots/`](screenshots/):

| Visual | Measure(s) |
|---|---|
| Revenue trend (line) | Total Rent Billed / Revenue Rolling 12M over `dim_date` |
| Occupancy gauge | Occupancy % |
| NOI by property (bar) | NOI by `dim_property[property_name]` |
| YoY card | Revenue YoY % |

*Screenshots pending — see `GUIDE.md` step 6.*

---

## Data & privacy

100% synthetic. Company, properties, tenants, cities, and every number are
generated with `faker` under a fixed seed, so the dataset is deterministic. No real
people, entities, clients, or financials appear anywhere in this repository.

## License

[MIT](LICENSE) © 2026 DataMind Consulting.

---

<sub>Built by **Ronald K. "Kenny" Bush** — Founder & Principal, DataMind Consulting ·
U.S. Navy veteran · Virginia SWaM-certified (#845287) · [datamindbi.com](https://datamindbi.com)</sub>
