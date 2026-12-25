# Can the operator test batch enter staging?

Check one fixed test event, region, market, selection, line and format across expected operators. Each delivery is [operator, UTC epoch seconds, decimal price string]. Require one fresh delivery per operator. Ages above 60 seconds are stale. Duplicate deliveries, absent operators, future timestamps and missing fields block staging. Inspect lab-a for replay and request the missing lab-c fixture. This checks data quality only. No betting or feed collection.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/feed-batch/report.py growth-kit/feed-batch/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/sportsbook-odds-feed-qa) · [Input](https://apify.com/erzia/sportsbook-odds-feed-qa/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~sportsbook-odds-feed-qa/builds/default/openapi.json)

The public example uses observations with a full key, observed_at and values.price, plus asOf. Optional offlineQa has its own contract. This compact batch is for the local staging gate only. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/feed-batch/verify.py`.
