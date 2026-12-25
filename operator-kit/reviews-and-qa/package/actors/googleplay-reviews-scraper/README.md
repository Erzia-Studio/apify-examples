# Android support operations

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use authorized **reviews Dataset JSON** snapshots. The reviews view exposes `appId`, `country`, `reviewId`, `rating`, `appVersion`, `date` and `changeType`. Verify capture times in your export log. Check app errors, filters, caps and all expected pages. A delta from `onlyNew` alone cannot establish both snapshots.

- **rating-recovery** — Within one app and locale, match unique reviews by `(appId, reviewId)` across pre-fix and post-fix captures. Keep the initial 1–2 star cohort. Copy the two ratings into `before` and `after` under a fresh anonymous key. A one-star review edited to two still needs review. HOLD unmatched or conflicting pairs.
- **device-sample** — The view lacks a device class and test results. Use a buyer-maintained mapping of feedback issues to test classes. Count distinct completed lab reproductions per class into `observed` and take `target` from the signed-off test plan. Two completed runs against a quota of five leave three. Never infer devices from `appVersion`.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**rating-recovery**

```json
{"authorized": true, "complete": true, "rows": [{"id": "pair-1", "before": 1, "after": 2}]}
```

**device-sample**

```json
{"authorized": true, "complete": true, "rows": [{"id": "tablet", "observed": 2, "target": 5}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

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
