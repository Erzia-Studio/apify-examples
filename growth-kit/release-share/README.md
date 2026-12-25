# Which platform needs a release investigation?

Compare two complete, equally scoped review samples. Supply a shared scope label covering apps, markets, filters and window length. Each platform has [low-star count (1–2), total rated]. Android rises by 15 percentage points while iOS stays flat. Check Android before widening rollout. Sample changes do not prove causation. A partial or zero-volume current sample holds the entire baseline. Only a complete comparison proposes a replacement.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/release-share/report.py growth-kit/release-share/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/google-play-app-store-review-monitor) · [Input](https://apify.com/erzia/google-play-app-store-review-monitor/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~google-play-app-store-review-monitor/builds/default/openapi.json)

previousSnapshot references a prior Actor snapshot. There is no matching input for a supplied current export. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/release-share/verify.py`.
