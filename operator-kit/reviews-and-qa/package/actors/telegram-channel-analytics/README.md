# Telegram planning

Run after `python3 install.py "Installed tools"` from the extracted six-v2 root. Read stdout as a draft handoff. No action is sent.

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
