# Check Shopify migration redirects that end in HTTP 200

Export your Shopify redirects, then create two columns: `old_url` and `expected_url`. Convert paths into absolute URLs using the correct old and destination origins. Check the old URLs you are allowed to test. Join the checker’s results back to the map on the requested URL. Compare `finalUrl` with the expected destination; don’t strip query parameters unless that is an intentional rule for this migration.

Example: `/old-coffee → /products/coffee` (200): expected target. `/old-tea → /` (200): wrong target if you expected `/products/tea`. `/old-mugs → timeout`: unverified. A 200 tells you how the endpoint responded, not whether the destination was correct. The expected-vs-actual comparison is a separate step, not a feature of the actor.

[See Erzia Studio’s Bulk URL Status Checker](https://apify.com/erzia/url-status-checker).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
