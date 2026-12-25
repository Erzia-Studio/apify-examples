# Review authorized normalized subscription price ladders and evidence freshness.

[Actor](https://apify.com/erzia/subscription-catalog-price-qa) · [Input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~subscription-catalog-price-qa/builds/default/openapi.json)

Avoid live collection, direct billing provider imports or unsupported currencies. Use synthetic demo GB monthly GBP catalog18 records, distinct evidence_id, observed_at and asOf. Local rules consume observations before Actor comparison. Dataset coverage and comparisons are separate outputs.

From the repository, change to `operator-kit/web-and-catalog`. Install here with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## Adapt the source observations

Use a permitted copy of **input JSON before comparison**. The default Dataset contains report fields such as `as_of`, `baseline`, `coverage` and `comparisons`. It cannot reliably reconstruct the original observations. If only the report survives, hold until the authorized source records are available. A billing provider export needs independent normalization.

Copy `asOf` unchanged and rename `observations` to `rows`. Add the local `case` and start with `complete: false`. Keep each row's `vertical`, `channel`, `key`, `status`, `observed_at`, `evidence_id` and `values`. Use distinct source references and timezone-aware timestamps from the original capture logs. Require observed status and no future records.

This CLI uses a fixed mapping. Only use `vertical: catalog18`, `key.region: GB`, monthly GBP records and one operator. Use `key.operator: demo` as a private alias for that single operator and map plan IDs to `key.plan` using your approved tier list. Keep that mapping privately. Preserve `values.currency`, `values.billing_period` (`month`) and `values.regular_price` as a decimal string. Do not relabel other currencies or periods.

- **ladder** — Require one basic and one plus observation in each of `catalog` and `partner_catalog` (four rows). Each must be within 300 seconds of the cutoff.
- **refresh** — Require one basic observation per channel (two rows). Keep stale evidence so the queue can identify what to refresh.

Set `complete: true` only after reconciling all expected records. Hold missing, duplicate or unavailable observations. Never fill missing prices with zero. Replace the path after `--input` below with your private file.

## ladder · Merchandising

After each tier edit verify Plus is strictly more expensive than Basic within each channel. Inspect signed regular_price differences. Use only complete pairs at most five minutes old.

[Local input](ladder/local.json) · [Expected queue](ladder/expected.json) · [Actor 1](ladder/actor-1.json)

```sh
python3 "My tools/subscription-catalog-price-qa.py" --case ladder --input "My tools/subscription-catalog-price-qa/ladder/local.json"
```

## refresh · Catalog operations

Before each price sign-off request new evidence from any channel older than 300 seconds at asOf. No price verdict follows from freshness alone. Missing channels block sign-off.

[Local input](refresh/local.json) · [Expected queue](refresh/expected.json) · [Actor 1](refresh/actor-1.json)

```sh
python3 "My tools/subscription-catalog-price-qa.py" --case refresh --input "My tools/subscription-catalog-price-qa/refresh/local.json"
```
