# Finishing Guide — build the report in Power BI Desktop

This repo ships the **semantic model as TMDL code** (`model/`), the **DAX measure
library** (`dax/`), and the **synthetic data** (`data/`). Power BI Desktop is an
interactive Windows app, so the *report* (visuals) is built there. These steps take
the model + data and produce a working report you can screenshot. Estimated time:
~30 minutes.

> Why build from the CSVs instead of opening a `.pbix`/`.pbip`? Power BI reports are
> authored interactively in Desktop; the durable, reviewable artifacts (the model and
> the DAX) live here as text. You generate your own `.pbip`/`.pbix` at the end.

---

## 1. Install Power BI Desktop
Install from the Microsoft Store, or download from
<https://powerbi.microsoft.com/desktop/>. It is free and Windows-only.

## 2. (Optional) Enable PBIP/TMDL save
If you want to save your finished work back as a text-based Power BI Project:
**File → Options and settings → Options → Preview features** → check
**Power BI Project (.pbip) save option** and **Store semantic model using TMDL
format** → OK → restart.

## 3. Load the data
1. **Get data → Text/CSV** and load all five files from `data/`:
   `dim_date.csv`, `dim_property.csv`, `dim_tenant.csv`, `fact_rent.csv`,
   `fact_expenses.csv`. Click **Load** for each (or **Transform** then Close & Apply).

## 4. Build the model (relationships)
In **Model view**, create these 5 relationships by dragging the key columns
(all many-to-one, single cross-filter, dimension → fact):
- `fact_rent[property_id]` → `dim_property[property_id]`
- `fact_rent[date_id]` → `dim_date[date_id]`
- `fact_expenses[property_id]` → `dim_property[property_id]`
- `fact_expenses[date_id]` → `dim_date[date_id]`
- `dim_tenant[property_id]` → `dim_property[property_id]`

Then select **`dim_date`** → **Table tools → Mark as date table** → choose
`date_id`. `dim_date` is a contiguous daily calendar (731 rows, no gaps), so this
validation passes cleanly. (Required for the time-intelligence measures.)

## 5. Add the measures
Open `dax/measures.dax`. For each measure: right-click the **`fact_rent`** table →
**New measure**, and paste the definition (name + expression). There are 15 measures.
(Faster: if you enabled TMDL, open **TMDL view**, and paste the `measure` blocks from
`model/.../tables/fact_rent.tmdl` in one go.)

Spot-check they work by dropping a couple onto a card visual.

## 6. Build the four core visuals
On the report canvas:

1. **Revenue trend (line chart)** — Axis: `dim_date` at the **Month** level (use the
   date hierarchy, or `dim_date[year]` + `dim_date[month]`, so the line plots one
   point per month, not 731 near-empty days) · Values: `Total Rent Billed` (add
   `Revenue Rolling 12M` as a second line).
2. **Occupancy gauge** — Value: `Occupancy %`. Set max to 1 (100%).
3. **NOI by property (clustered bar)** — Axis: `dim_property[property_name]` ·
   Values: `NOI`. Sort descending.
4. **Revenue YoY % (card/KPI)** — Field: `Revenue YoY %`; add a `Total Rent Billed`
   card beside it.

Tidy the layout and add a title ("Northwind Property Group — Portfolio Overview").

## 7. Capture screenshots
For each visual (or the whole page) use **Copy visual as image** or a screen-capture
tool, and save PNGs into `screenshots/`. Suggested names (the README references
these): `revenue-trend.png`, `occupancy-gauge.png`, `noi-by-property.png`,
`yoy-card.png`, `overview.png`.

## 8. (Optional) Save your Power BI Project + publish
- **File → Save as → Power BI Project (.pbip)** to save your work as text (a real
  Desktop-generated project you can commit alongside the model here).
- **Publish → My workspace** if you want a live Power BI Service link.

## 9. Commit
```
git add -A
git commit -m "Add Power BI report visuals and screenshots"
git push
```

---

**Reminder:** all data is synthetic. Nothing in this repo, or in any screenshot you
add, should contain real names, entities, clients, or financials.
