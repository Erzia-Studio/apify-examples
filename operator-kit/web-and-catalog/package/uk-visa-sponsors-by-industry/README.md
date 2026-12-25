# Inspect current UK employer route evidence and industry tags for internal review.

[Actor](https://apify.com/erzia/uk-visa-sponsors-by-industry) · [Input](https://apify.com/erzia/uk-visa-sponsors-by-industry/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~uk-visa-sponsors-by-industry/builds/default/openapi.json)

Avoid historical coverage, job prospects, legal or eligibility decisions. Company links are inferred. Preserve companyNumber as text, matchBasis, registerDate and companiesHouseDate. Check SUMMARY.nextCursor and all requested numbers before interpreting. Synthetic dates are illustrative.

From the repository, change to `operator-kit/web-and-catalog`. Install here with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## Adapt a current shortlist

Use authorized existing results for a `companyNumbers` lookup with no route, SIC, industry or other narrowing filters. A filter on the attribute under review can hide exceptions. Export every default Dataset page as **JSON** to preserve arrays. Keep each run's status and default key-value store `SUMMARY` alongside it.

1. Start a private copy of local.json with `complete: false`. Set `numbers` from the original eight-character strings in `companyNumbers`, preserving leading zeros. Set `edition` from the verified register date.
2. Check every run for `SUCCEEDED`. Reconcile each page's delivered count with its SUMMARY. Follow the recorded cursor chain across identical filters and one Home Office and Companies House snapshot. Reject gaps, changed revisions and failed writes. Require final `SUMMARY.status` of `SUCCESS_COMPLETE` and copy its `nextCursor` (null) to the top level.
3. Copy one row per requested number into `rows` with `companyNumber`, `matchBasis`, `registerDate` and `companiesHouseDate`. For `case: routes` preserve the full `routes` array and set `required` to the route label from your brief. For `case: industry` preserve `sicCodes` and set `required` to the five-digit string from your internal classification. Do not substitute the first licence or an inferred tag.
4. Only attest `complete: true` if both dates are consistent across rows, the chosen array is populated and the returned numbers exactly cover the request without duplicates. Replace the sample after `--input` below.

**Stop example.** Even with a SUCCEEDED run, `{"status":"PARTIAL_LIMIT","nextCursor":null}` in SUMMARY maps to local `{"complete":false,"nextCursor":null}` (fields shown in isolation). The CLI trusts your attestation and cannot inspect SUMMARY. Budget limits, source failures, empty pages or missing matches leave coverage unresolved. Never treat them as evidence that an employer lacks a route.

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
