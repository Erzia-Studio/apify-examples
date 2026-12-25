# Check one or two Shopify redirect exports locally

Use one Dataset JSON export to check a migration against the approved map. Use two exports when you also need to see what changed; keep the map and checker settings the same for both. The [URL Status Checker example in Apify Store](https://apify.com/erzia/url-status-checker/examples/check-redirects-after-a-site-migration) reports the final URLs. This local tool compares them with the approved targets and returns a release decision. It never calls Apify or a website and needs no credentials.

## Check one export

Requires Node.js 18 or newer. From this directory:

```sh
node compare.cjs map.json after.json > current-check.json
```

The synthetic example returns `FAIL`: two correct targets, one wrong target at HTTP 200, one confirmed broken link and one unverified response (HTTP 429). For your own check, replace `map.json` and `after.json` with your approved map and one complete Dataset JSON export; keep **Only problems** off. The `verdict` and `reason` fields explain each row. Missing or duplicate matches and malformed responses stay unverified; out-of-map rows are counted in `excluded`. A confirmed issue yields `FAIL`; without a confirmed issue, incomplete or out-of-scope data yields `INCONCLUSIVE`. A one-export report describes only that run.

## Compare two exports

Requires Node.js 18 or newer. From this directory:

```sh
node compare.cjs map.json before.json after.json > comparison.json
```

The synthetic example returns `FAIL`: one unchanged URL, two new issues (wrong destination at HTTP 200 and a confirmed 410), one fixed redirect and one unverified 429. A response may contain both confirmed problems and unverified rows. Do not treat the sample as a cloud run.

## Use your exports

1. Create a JSON array of `{ "old_url": "...", "expected_url": "..." }` records. Use absolute URLs and one row per old URL.
2. Export ordinary Dataset JSON from both checker runs, using the same map and fixed scope. Keep **Only problems** off so the Dataset includes successful HTTP responses. Each row uses `url`, `finalUrl`, `status` and optional `error`. Supply the earlier run first. The tool cannot verify dates, scope or run completion from these arrays: check them before applying the decision.
3. Compare exact URL strings, including case, trailing slashes and query strings. Clean equivalent URLs explicitly if your migration policy allows it; this tool does not guess. A timeout, 429, a duplicate, a missing or malformed row stays unverified. A row with a request error or missing final URL is not a confirmed 404/410.
4. Review the output. `FAIL` means the current results have a confirmed broken link or wrong target. `INCONCLUSIVE` means data is incomplete or the scope is inconsistent. `PASS` means both supplied snapshots cover the same map and the current qualified results agree with it. No result verifies that the destination is the right page by content.

The command exits 0 for all valid reports, including `FAIL` and `INCONCLUSIVE`. For CI, read the JSON decision explicitly. An unreadable or malformed input exits 2. Do not commit customer exports or URLs with tokens.

The three JSON files are synthetic. Prepared by Erzia Studio with AI assistance.

For local verification of both modes, run `node --test compare.test.cjs`. The tests use synthetic exports and make no network calls.
