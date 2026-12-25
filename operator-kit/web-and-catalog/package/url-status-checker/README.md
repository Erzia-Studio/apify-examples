# Check file delivery and response time after an owned public site release.

[Actor](https://apify.com/erzia/url-status-checker) · [Input](https://apify.com/erzia/url-status-checker/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~url-status-checker/builds/default/openapi.json)

Avoid private URLs, load tests and availability guarantees. A 2xx with changed finalUrl or an error goes to HOLD. Read url, status, ok and error first.

Install from the extracted root with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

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
