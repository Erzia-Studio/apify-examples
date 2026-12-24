# Select migration screenshots from verified redirect destinations

A website release needs two checks: did the old URL reach its approved destination, and is the resulting screenshot worth handing to a reviewer? This local adapter joins exports from [URL Status Checker](https://apify.com/erzia/url-status-checker) and [Website Screenshot](https://apify.com/erzia/website-screenshot). It makes no requests, takes no screenshots and does not start an Actor. The fixture models normalized records, not a guarantee of the two live Dataset schemas.

## Run the synthetic example

```sh
node handoff.mjs synthetic-input.json
node --test handoff.test.mjs
```

Requires Node.js 18 or newer. You should see two capture candidates: Catalog and Contact. A 200 that lands on the homepage instead of Help is an exception, as is the Pricing upstream error. Catalog has capture evidence for a visual reviewer; Contact is still in manual review because stabilization was partial.

## Apply it to your release

1. Build an approved `oldUrl` → `expectedUrl` map from URLs you are allowed to test. This intentionally strict example expects unique old URLs and distinct expected URLs. Consolidate many-to-one mappings separately before using it.
2. Run the URL checker separately and export JSON with **Only problems** off. Map the downloaded fields into `urlStatusRows`. Set `screenshotRows` to an empty array for the first local run. `captureCandidates` then shows destinations whose final URL exactly matches the approved URL and returned 2xx without a request error.
3. Pass only those authorized destinations to your screenshot workflow if you choose to capture. Check pricing and limits first. Adapt the capture records to `screenshotRows` and rerun the script. `captureEvidence` reports fully stabilized evidence rows; a listed file hash is recorded metadata, not a fresh verification of the bytes or visual correctness.
4. Treat `manualReviewQueue`, `exceptions`, and `unconfirmed` separately. Do not mark missing, duplicate, malformed or unexpected records as accepted. Verify that both exports belong to the same release window before deciding. This adapter does not validate timestamps against a release ID.

All demo records are synthetic. Never publish private URLs or capture links. Prepared by Erzia Studio with AI assistance.
