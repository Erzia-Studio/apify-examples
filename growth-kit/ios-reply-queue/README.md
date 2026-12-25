# Which iOS build has unanswered complaints?

For one storefront, supply one row per distinct authorized review as [version, stars, hasDeveloperReply]. Group 1–2 star complaints by version and prioritize unanswered counts. Check build 9.2 first. A reply does not establish a resolution. A null version stays unassigned.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/ios-reply-queue/report.py growth-kit/ios-reply-queue/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/appstore-reviews-scraper) · [Input](https://apify.com/erzia/appstore-reviews-scraper/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~appstore-reviews-scraper/builds/default/openapi.json)

The public apps selector and reviewEvidence switch provide no documented owner-export import. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/ios-reply-queue/verify.py`.
