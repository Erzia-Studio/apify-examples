# Which Android issue recurs across builds?

Start with one manually tagged symptom per distinct review for one app and locale in equal windows. Rows are [version, symptom, stars]. Count 1–2 star reports by symptom and build. Two reports in the candidate and an increase over the reference put login on the reproduction list. This count heuristic is sensitive to review volume. Unknown versions cannot establish a regression, so resolve those rows separately before analysis.

## Reproduce the synthetic report

From the extracted root with Python 3.9+ and no dependencies, run

```sh
python3 growth-kit/android-regression/report.py growth-kit/android-regression/input.json
```

Compare stdout with [expected.json](expected.json). [input.json](input.json) is a local fixture. The script reads one file, prints JSON and never writes state or contacts a service. Invalid input exits with code 1. Use only records you have permission to process and remove personal details. The authorization flag records your assertion only.

## Integration boundary

[Related Actor](https://apify.com/erzia/googleplay-reviews-scraper) · [Input](https://apify.com/erzia/googleplay-reviews-scraper/input-schema) · [Public API schema](https://api.apify.com/v2/acts/erzia~googleplay-reviews-scraper/builds/default/openapi.json)

The apps field identifies targets. reviewEvidence saves emitted rows and does not import this tagged table. Keep this example offline. Neither file represents a live run.
Run the fixture and edge checks from the same root with `python3 growth-kit/android-regression/verify.py`.
