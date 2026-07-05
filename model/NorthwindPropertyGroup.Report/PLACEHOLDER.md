# Report definition — placeholder

This `.Report` folder is intentionally a **stub**. It contains only the
`definition.pbir` pointer that binds the report to the sibling
`NorthwindPropertyGroup.SemanticModel`.

A real report also has a `definition/` subtree (`report.json`, `pages/…`,
visual containers) that Power BI Desktop generates **when you build visuals in
the canvas**. That content is authored interactively in Desktop, not by hand,
so it is not checked in here.

When you open `NorthwindPropertyGroup.pbip` and build the four core visuals
(see `../../GUIDE.md`), Desktop will populate this folder. Commit it afterward
if you want the report layout under source control too.
