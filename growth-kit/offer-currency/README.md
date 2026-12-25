# Did the approved currency survive localization?

Match a single approved revision to an authorized snapshot using [operator, test region, offer, revision]. A GBP label in place of EUR requires editorial review even with identical minor units. A missing field or another revision leaves the decision unresolved. Values use integer hundredths for this EUR/GBP exercise. No conversion, collection or legal judgment.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/offer-currency/report.py growth-kit/offer-currency/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/casino-offer-qa) · [Input](https://apify.com/erzia/casino-offer-qa/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~casino-offer-qa/builds/default/openapi.json)

The Actor exposes observations, asOf and optional approvedTerms with ownership and approved_terms. The local revision and minor-unit structure below has no confirmed nested mapping. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/offer-currency/verify.py`.
