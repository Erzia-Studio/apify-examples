---
name: telegram-editorial-mix
description: Use authorized offline batches to restore a planned mix of post formats or hold unreliable reporting windows.
---

# Telegram planning

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/telegram-channel-analytics/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Restore a planned mix of post formats

Use anonymous synthetic totals by format for one cycle. Surface only shortfalls versus the editorial plan. Repeat before scheduling the next cycle. Required row fields: id published:int planned:int. Recipient: Editorial planner.

```sh
python3 telegram-channel-analytics.py --case format-mix --input actors/telegram-channel-analytics/format-mix.json
```

## Hold unreliable reporting windows

Use one row per anonymous interval with positive post count and number with measured counters. Hold intervals below 90% coverage. Repeat after reconciliation. No reach or identity inference. Required row fields: id posts:int measured:int. Recipient: Analytics.

```sh
python3 telegram-channel-analytics.py --case counter-coverage --input actors/telegram-channel-analytics/counter-coverage.json
```

[Actor](https://apify.com/erzia/telegram-channel-analytics) · [Input and output metadata](https://apify.com/erzia/telegram-channel-analytics/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~telegram-channel-analytics/builds/default/openapi.json)

Published input fields: channels, maxPostsPerChannel, dateFrom, includePosts, includeAnalytics, onlyAds, offlineCohorts. Output links: posts, analytics, offlineCohorts. offlineCohorts describes one ageBracket and before/after arrays from a separate local tool. These synthetic totals are outside that format. Never identify people or channels. Local rows and handoffs are independent of those contracts.
