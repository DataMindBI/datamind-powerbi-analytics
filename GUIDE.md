# Finishing Guide — build the report in Power BI Desktop

This repo ships the semantic model as code. To turn it into a live report with
visuals and screenshots, follow these steps. Estimated time: ~30 minutes.

---

## 1. Install Power BI Desktop
- Install from the Microsoft Store, or download from
  <https://powerbi.microsoft.com/desktop/>. It is free and Windows-only.

## 2. Enable the PBIP / TMDL preview features
1. Open Power BI Desktop.
2. **File → Options and settings → Options → Preview features.**
3. Check **Power BI Project (.pbip) save option**.
4. Check **Store semantic model using TMDL format**.
5. Click OK and restart Power BI Desktop.

## 3. Open the project
- **File → Open** → browse to
  `model/NorthwindPropertyGroup.pbip` and open it.
- If Desktop declines to open the hand-authored project (compatibility-level
  mismatch), see the fallback in step 3b.

### 3b. Fallback (only if step 3 fails)
1. Start a blank report. **Get data → Text/CSV**, load all five files from
   `data/`. In **Model view**, create the relationships listed in step 5.
2. Open **TMDL view** (left rail), and for each table drag it in, or paste the
   `measure` blocks from `dax/measures.dax` onto the corresponding table.
3. **File → Save as → Power BI Project (.pbip)** to regenerate a clean project.

## 4. Point the model at the data
1. **Transform data → Manage parameters.**
2. Set **`DataFolder`** to the absolute path of this repo's `data/` folder,
   e.g. `C:\Users\<you>\datamind-powerbi-analytics\data`.
3. **Close & Apply**, then **Refresh**. All five tables should load.

## 5. Confirm the model
- **Model view** — verify these 5 relationships (many-to-one, single direction,
  dimension → fact):
  - `fact_rent[property_id]` → `dim_property[property_id]`
  - `fact_rent[date_id]` → `dim_date[date_id]`
  - `fact_expenses[property_id]` → `dim_property[property_id]`
  - `fact_expenses[date_id]` → `dim_date[date_id]`
  - `dim_tenant[property_id]` → `dim_property[property_id]`
- Select **`dim_date`** → **Table tools → Mark as date table** → choose
  `date_id`. `dim_date` is a contiguous daily calendar (731 rows, no gaps), so
  this validation passes cleanly. (Required for the time-intelligence measures.)
- Confirm the measures appear on `fact_rent` (or move them to a `_Measures`
  table if you prefer).

## 6. Build the four core visuals
On the report canvas:

1. **Revenue trend (line chart)**
   - Axis: `dim_date[date_id]` (the facts are monthly, so use the auto date
     hierarchy at the **Month** level — or add `dim_date[year]` +
     `dim_date[month]` — so the line plots one point per month rather than 731
     mostly-empty days) · Values: `Total Rent Billed` (add `Revenue Rolling 12M`
     as a second line).
2. **Occupancy gauge**
   - Value: `Occupancy %`. Set max to 1 (100%).
3. **NOI by property (clustered bar)**
   - Axis: `dim_property[property_name]` · Values: `NOI`. Sort descending.
4. **Revenue YoY % (card / KPI)**
   - Field: `Revenue YoY %`. Add a `Total Rent Billed` card beside it.

Tidy the layout, add a title ("Northwind Property Group — Portfolio Overview").

## 7. Capture screenshots
- For each visual (or the whole page): use **Copy visual as image**, or a
  screen-capture tool, and save PNGs into `screenshots/`. Suggested names:
  `revenue-trend.png`, `occupancy-gauge.png`, `noi-by-property.png`,
  `yoy-card.png`, `overview.png`.
- The README references these filenames — matching them makes the images render.

## 8. (Optional) Publish
- **Publish → My workspace** to push to the Power BI Service, if you want a live
  link for the portfolio. Not required for the repo.

## 9. Commit the finished artifacts
- After building visuals, Desktop populates
  `model/NorthwindPropertyGroup.Report/definition/`. Commit that plus the new
  `screenshots/*.png`:
  ```
  git add -A
  git commit -m "Add rendered report visuals and screenshots"
  ```

---

**Reminder:** all data is synthetic. Nothing in this repo, or in any screenshot
you add, should contain real names, entities, clients, or financials.
