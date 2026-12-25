# Check file delivery and response time after an owned public site release.

[Actor](https://apify.com/erzia/url-status-checker) · [Input](https://apify.com/erzia/url-status-checker/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~url-status-checker/builds/default/openapi.json)

Avoid private URLs, load tests and availability guarantees. A 2xx with changed finalUrl or an error goes to HOLD. Read url, status, ok and error first.

From the repository, change to `operator-kit/web-and-catalog`. Install here with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## Adapt existing checks

Export **all fields as JSON** from the default Dataset of each authorized, SUCCEEDED run. Check the saved input for GET and `onlyProblems: false`. Exclude HEAD and problem-only reports. Start a copy of the relevant local.json with `complete: false`. Set the top-level `url` from your release plan. The CLI accepts a simple public HTTPS path without query or fragment. Do not trim a different URL to make it fit.

Copy one row per run for that exact target into `rows`, preserving `url`, `finalUrl`, `status`, `ok` and `error`. Require an unchanged destination, 2xx, true and null respectively. Hold on missing or duplicate observations, errors or uncertain coverage.

- **downloads** — Keep one row with the reported `contentType`. For example, `text/html; charset=utf-8` produces a review for a PDF target. Missing MIME evidence stays unresolved. This checks the reported type only.
- **latency** — Keep three independent rows with integer `responseTimeMs` (total time including redirects, not TTFB). Add `sampleAt` to each row from its run's distinct timezone-aware `finishedAt` as a run-level time proxy. Add positive integer `limitMs` at the top level from your performance policy. Never duplicate a row to reach three.

Set `case` to the selected name and `complete: true` only after these checks. Substitute your private JSON path for the sample after `--input` below.

## downloads · Content operations

Did the guide link turn into an HTML fallback? After each CMS deploy inspect contentType on one successful GET. Replace the mapping if it is not application/pdf. A MIME match cannot validate file contents.

[Local input](downloads/local.json) · [Expected queue](downloads/expected.json) · [Actor 1](downloads/actor-1.json)

```sh
python3 "My tools/url-status-checker.py" --case downloads --input "My tools/url-status-checker/downloads/local.json"
```

## latency · Performance engineering

After each hosting change, profile pages whose median responseTimeMs exceeds limitMs. Use three separate exports of the same request with distinct local sampleAt timestamps. This is triage from sparse observations.

[Local input](latency/local.json) · [Expected queue](latency/expected.json) · [Actor 1](latency/actor-1.json)

```sh
python3 "My tools/url-status-checker.py" --case latency --input "My tools/url-status-checker/latency/local.json"
```
