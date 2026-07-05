# Semantic model (TMDL) — Northwind Property Group

This folder is the **Power BI semantic model expressed as TMDL** (Tabular Model
Definition Language) — the human-readable, source-control-friendly text format for
Power BI / Analysis Services models. It is **model-as-code**: tables, data types,
relationships, and all 15 measures live as text you can diff and review, not a binary
`.pbix`.

## Layout

```
model/
└── NorthwindPropertyGroup.SemanticModel/
    ├── definition.pbism                        # semantic-model item manifest
    └── definition/
        ├── model.tmdl                          # model-level props + table refs
        ├── database.tmdl                       # compatibility level
        ├── relationships.tmdl                  # 5 star-schema relationships
        ├── expressions.tmdl                    # DataFolder path parameter
        └── tables/
            ├── dim_property.tmdl
            ├── dim_tenant.tmdl
            ├── dim_date.tmdl                    # contiguous daily calendar
            ├── fact_rent.tmdl                  # + all 15 measures live here
            └── fact_expenses.tmdl
```

## How to use it

The TMDL here is the **reference model**. To get a working, refreshable report with
visuals, build it in Power BI Desktop from the CSVs in `data/` and add the measures
from `dax/measures.dax` — the full walkthrough (and screenshot step) is in
[`../GUIDE.md`](../GUIDE.md). Save-As at the end produces your own Desktop-native
`.pbip`/`.pbix`.

- **Tabular Editor** users can open this `.SemanticModel` folder directly to inspect
  or edit the model as TMDL.
- The measures are also available as a flat, copy-paste list in
  [`../dax/measures.dax`](../dax/measures.dax).

## Why TMDL-as-code (and not a committed `.pbix`)

A binary `.pbix` doesn't diff, doesn't code-review, and hides its logic. Expressing
the model in TMDL keeps the semantic layer — relationships, column types, and every
DAX measure — as reviewable source. The interactive report layer (visual layout) is
authored in Desktop and captured as screenshots.
