# Mobile incident desk

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use an authorized **reviews Dataset JSON** export. Match both platforms for one app pair, storefront scope and week using `store`, `appId`, `reviewId`, `date` and permitted original `text`. Reconcile both stores against the summary and expected delivery. A capped, filtered or change-only sample cannot establish full coverage. Deduplicate on `(store, appId, reviewId)` across storefronts. Resolve conflicting edits at the same cutoff before counting. Keep text and source IDs out of the CLI.

- **shared-issue** — Have a reviewer code the original text using one symptom dictionary. Count distinct reviews per symptom per platform into `android` and `ios`. Three Android rows with one duplicate plus two iOS rows tagged login yield the first row below.
- **translation-load** — A language reviewer must confirm the original language. `country` and `markets` identify storefronts. Even Google's `reviewerLanguage` reflects device settings and cannot establish text language. Join the outstanding translation register, group by confirmed language and take `capacity` from the same period's staffing plan. Two Android and one iOS outstanding French reviews for one slot yield the second row. HOLD unknown language or translation state.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**shared-issue**

```json
{"authorized": true, "complete": true, "rows": [{"id": "login", "android": 2, "ios": 2}]}
```

**translation-load**

```json
{"authorized": true, "complete": true, "rows": [{"id": "fr", "android": 2, "ios": 1, "capacity": 1}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Route symptoms affecting both stores

Count distinct tagged complaints per symptom in the same market and week. Route at least two on each platform to a joint investigation. Repeat after a patch to see which escalations remain. Counts cannot establish a shared cause.

Fields: id and android:int ios:int. The example sends item-a to the Engineering queue for “joint investigation”. Item-b needs no action.

```sh
python3 "Installed tools/google-play-app-store-review-monitor.py" --case shared-issue --input "Installed tools/actors/google-play-app-store-review-monitor/shared-issue.json"
```

[Fixture](shared-issue.json) · [Expected handoff](shared-issue.expected.json)

## Plan translation overflow

Use one row per language with outstanding translation counts and available slots. Reserve only the excess over capacity. Repeat when the staffing rota changes.

Fields: id and android:int ios:int capacity:int. The example sends item-a to the Localization queue for “reserve translation slots”. Item-b needs no action.

```sh
python3 "Installed tools/google-play-app-store-review-monitor.py" --case translation-load --input "Installed tools/actors/google-play-app-store-review-monitor/translation-load.json"
```

[Fixture](translation-load.json) · [Expected handoff](translation-load.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/google-play-app-store-review-monitor) · [Input and output metadata](https://apify.com/erzia/google-play-app-store-review-monitor/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~google-play-app-store-review-monitor/builds/default/openapi.json)

Published input fields: androidAppId, iosAppId, countries, limitPerStore, maxRating, previousSnapshot. Output links: summary, snapshot, reviews, csv. previousSnapshot is for a prior Actor snapshot. No current owner-export import is documented. Local rows and handoffs are independent of those contracts.
