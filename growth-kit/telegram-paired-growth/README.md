# How many views arrived after the first day?

Use anonymous paired counts from the same posts at 24 and 72 hours. Each row is [early views, late views]. Exclude incomplete pairs and counter decreases. The two usable posts gained 40 views on average. Inspect excluded pairs before changing the reporting window. Counters do not measure unique viewers.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/telegram-paired-growth/report.py growth-kit/telegram-paired-growth/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/telegram-channel-analytics) · [Input](https://apify.com/erzia/telegram-channel-analytics/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~telegram-channel-analytics/builds/default/openapi.json)

offlineCohorts requires authorized=true, a single ageBracket and before/after aggregate arrays from the local cohorts tool. Two ages of paired counts require a separate local analysis. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/telegram-paired-growth/verify.py`.
