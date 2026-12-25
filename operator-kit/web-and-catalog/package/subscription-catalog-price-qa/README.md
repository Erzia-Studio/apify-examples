# Review authorized normalized subscription price ladders and evidence freshness.

[Actor](https://apify.com/erzia/subscription-catalog-price-qa) · [Input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~subscription-catalog-price-qa/builds/default/openapi.json)

Avoid live collection, direct billing provider imports or unsupported currencies. Use synthetic demo GB monthly GBP catalog18 records, distinct evidence_id, observed_at and asOf. Local rules consume observations before Actor comparison. Dataset coverage and comparisons are separate outputs.

Install from the extracted root with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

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
