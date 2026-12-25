# Android support operations

Run after `python3 install.py "Installed tools"` from the extracted six-v2 root. Read stdout as a draft handoff. No action is sent.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Reopen unresolved low ratings after a fix

Use matched, anonymous before and after star pairs for reviews initially rated one or two. Recheck those still below three after each fix. A rating shift does not prove resolution.

Fields: id and before:int after:int. The example sends item-a to the Customer care queue for “recheck fix”. Item-b needs no action.

```sh
python3 "Installed tools/googleplay-reviews-scraper.py" --case rating-recovery --input "Installed tools/actors/googleplay-reviews-scraper/rating-recovery.json"
```

[Fixture](rating-recovery.json) · [Expected handoff](rating-recovery.expected.json)

## Fill device testing gaps

For each device class flagged in authorized Android feedback, compare completed reproductions with a planned positive test quota. Repeat after lab sessions to allocate remaining tests.

Fields: id and observed:int target:int. The example sends item-a to the Device lab queue for “schedule additional tests”. Item-b needs no action.

```sh
python3 "Installed tools/googleplay-reviews-scraper.py" --case device-sample --input "Installed tools/actors/googleplay-reviews-scraper/device-sample.json"
```

[Fixture](device-sample.json) · [Expected handoff](device-sample.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/googleplay-reviews-scraper) · [Input and output metadata](https://apify.com/erzia/googleplay-reviews-scraper/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~googleplay-reviews-scraper/builds/default/openapi.json)

Published input fields: apps, country, language, maxReviewsPerApp, sort, minRating, maxRating, dateFrom, onlyNew, stateStoreName, includeAppInfo, reviewEvidence. Output links: reviews, apps. apps selects targets. reviewEvidence saves emitted data. No owner-export import is documented. Local rows and handoffs are independent of those contracts.
