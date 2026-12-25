# Telegram planning

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use only buyer-authorized, anonymous **aggregate counts**. The Actor's posts Dataset JSON view lists `postId`, `date`, `views` and `isAd`. The analytics view lists `postsAnalyzed`, `avgViews` and `error`. These fields describe possible buyer-side evidence only. Keep the preview synthetic and exclude channel names, post IDs and content. Reconcile full windows against the owner's publishing register, including posts outside any capped or ad-only sample.

- **format-mix** — The owner counts unique published posts by manually assigned editorial format into `published` and supplies `planned` from the same cycle's calendar. Two explainers against five planned leave three. Ad status does not establish format.
- **counter-coverage** — The owner supplies `posts` from a complete interval register and `measured` from matched posts with a valid numeric view count at one cutoff. A recorded zero counts as measured. Eight measured out of ten with two confirmed missing counters yields the second row. HOLD unknown denominators or incomplete delivery. Averages cannot recover this count.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**format-mix**

```json
{"authorized": true, "complete": true, "rows": [{"id": "explainer", "published": 2, "planned": 5}]}
```

**counter-coverage**

```json
{"authorized": true, "complete": true, "rows": [{"id": "week-1", "posts": 10, "measured": 8}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Restore a planned mix of post formats

Use anonymous synthetic totals by format for one cycle. Surface only shortfalls versus the editorial plan. Repeat before scheduling the next cycle.

Fields: id and published:int planned:int. The example sends item-a to the Editorial planner queue for “plan more posts”. Item-b needs no action.

```sh
python3 "Installed tools/telegram-channel-analytics.py" --case format-mix --input "Installed tools/actors/telegram-channel-analytics/format-mix.json"
```

[Fixture](format-mix.json) · [Expected handoff](format-mix.expected.json)

## Hold unreliable reporting windows

Use one row per anonymous interval with positive post count and number with measured counters. Hold intervals below 90% coverage. Repeat after reconciliation. No reach or identity inference.

Fields: id and posts:int measured:int. The example sends item-a to the Analytics queue for “hold window”. Item-b needs no action.

```sh
python3 "Installed tools/telegram-channel-analytics.py" --case counter-coverage --input "Installed tools/actors/telegram-channel-analytics/counter-coverage.json"
```

[Fixture](counter-coverage.json) · [Expected handoff](counter-coverage.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/telegram-channel-analytics) · [Input and output metadata](https://apify.com/erzia/telegram-channel-analytics/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~telegram-channel-analytics/builds/default/openapi.json)

Published input fields: channels, maxPostsPerChannel, dateFrom, includePosts, includeAnalytics, onlyAds, offlineCohorts. Output links: posts, analytics, offlineCohorts. offlineCohorts describes one ageBracket and before/after arrays from a separate local tool. These synthetic totals are outside that format. Never identify people or channels. Local rows and handoffs are independent of those contracts.
