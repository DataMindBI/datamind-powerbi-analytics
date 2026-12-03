# Alderline Commission Review

An editable, read-only Fabric Apps portfolio pilot for a fictional distributor. Review sales by channel and territory, follow the totals to an invoice line, or isolate an exception before a commission is approved. This is a source example, not a live service.

## Try it locally

Use Node 24. Run `npm test` and `npm run build`, then open `dist/index.html` in a browser. No package installation or network access is needed to build or open the preview. Serve only `dist` if using a local web server.

| Scenario | Expected |
| --- | --- |
| All records | $304,850 net sales; $13,975 calculated commission; 16 lines |
| Distribution | $201,000 net sales; $7,744 commission |
| Territory: Unmapped | $7,400 in sales remains visible; two lines on hold; commission not calculated |
| Signed credit | -$1,200 sales and -$48 commission; not excluded from the totals |

## Fabric hosting

The included Rayfin configuration enables protected static hosting and Fabric sign-in. It does not enable the data, storage, or function services. The app displays a static synthetic fixture; it is not a model-backed app or a demonstration of row-level security. No client data, tenant identifiers or private URLs are included.

To deploy in your own authorized workspace, follow [Microsoft's deployment guide](https://learn.microsoft.com/en-us/fabric/apps/deploy-app). Preview the exact target with a dry run. Keep hosting protected and verify both authorized-viewer and signed-out behavior before sharing. Never enable anonymous access as a shortcut. See [protected hosting behavior](https://learn.microsoft.com/en-us/fabric/apps/hosting). The code does not contain authentication credentials.

Native Power BI is a separate implementation. A future model-backed app should reconcile to the model and test viewer permissions before claiming parity with the service.
