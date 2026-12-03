# Contract Labor & Level of Effort

A native Power BI work sample for a **fictional federal labor-hour task order**. It answers three questions: Will the program run out of authorized effort? Why does direct labor cost differ from potential government billing? Which source entry needs a decision?

![Power BI Program Controls: 1,440 charged hours, 2,000 authorized, and a 2,080-hour forecast.](program-controls.png)

## Follow one decision

1. **Program Controls:** The forecast is 2,080 hours against 2,000 authorized. The two work packages account for the 80-hour gap. Funding and the contractual billing ceiling are tracked separately, not summed across work packages.
2. **[Labor Cost & Billing](labor-cost-and-billing.png):** The closed period has 160 approved hours and $8,900 in posted direct labor cost. The as-of billing reconciliation shows $20,700 eligible but unbilled **before** funding and ceiling checks. Payroll and the contract use separate effective-dated rates; the report also exposes a $75 unlinked payroll posting.
3. **[Labor Review](labor-review.png):** Drill from a work package to the underlying time entries, approval status, rate version and billing records. The example shows how a duplicate invoice line is excluded while the credit/reissue history stays visible.

## Open in Power BI Desktop

[Download the editable project ZIP](contract-labor-powerbi-source.zip). Extract it completely, open **Contract Labor and Level of Effort v2.pbip**, and refresh locally. Keep the report and semantic model folders together. No sign-in, gateway, live data source or credentials are needed for the sample. The ZIP includes the synthetic fixtures, model definitions, reproducible tests and the build-time QA receipt.

**Verified locally:** All three native pages rendered from a clean extraction, and 62 checks passed against the running model. Historical slicers, work-package drillthrough and the return to Program Controls were tested. The bundled receipt predates the final owner-confirmed Back navigation check. Full keyboard coverage, cold-start performance and Power BI Service were not tested.

All records, identities, rates and contract terms are synthetic. This is a reporting example, not payroll processing, an invoice, or a compliance certification.
