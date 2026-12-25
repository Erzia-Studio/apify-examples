# Inspect current UK employer route evidence and industry tags for internal review.

[Actor](https://apify.com/erzia/uk-visa-sponsors-by-industry) · [Input](https://apify.com/erzia/uk-visa-sponsors-by-industry/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~uk-visa-sponsors-by-industry/builds/default/openapi.json)

Avoid historical coverage, job prospects, legal or eligibility decisions. Company links are inferred. Preserve companyNumber as text, matchBasis, registerDate and companiesHouseDate. Check SUMMARY.nextCursor and all requested numbers before interpreting. Synthetic dates are illustrative.

Install from the extracted root with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## routes · Research desk

When the current register refreshes, check whether a requested route appears anywhere in routes for a shortlisted number. A mismatch prompts manual source review. No missing row is a negative finding.

[Local input](routes/local.json) · [Expected queue](routes/expected.json) · [Actor 1](routes/actor-1.json)

```sh
python3 "My tools/uk-visa-sponsors-by-industry.py" --case routes --input "My tools/uk-visa-sponsors-by-industry/routes/local.json"
```

## industry · Data stewardship

When a Companies House reference refreshes, reconcile an internal industry tag with sicCodes on the current linked register row. Review conflicting tags before reclassification. Codes come from the company reference.

[Local input](industry/local.json) · [Expected queue](industry/expected.json) · [Actor 1](industry/actor-1.json)

```sh
python3 "My tools/uk-visa-sponsors-by-industry.py" --case industry --input "My tools/uk-visa-sponsors-by-industry/industry/local.json"
```
