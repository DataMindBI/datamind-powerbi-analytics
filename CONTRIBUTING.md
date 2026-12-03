# Contributing

Follow the [Power BI Desktop finishing guide](GUIDE.md) to load the five synthetic CSVs, build the model, and check the visuals. The current model has five relationships, a contiguous 731-row calendar, and 15 measures. Spot-check measures in Desktop when changing model behavior.

Keep all data synthetic. Preserve the checked-in fixed-seed fixtures. Update the documented row counts if you replace them with a new synthetic scenario. When editing measures, keep the [DAX library](dax/measures.dax), [TMDL model](model/), and [README measure catalog](README.md#measure-catalog) in sync.
