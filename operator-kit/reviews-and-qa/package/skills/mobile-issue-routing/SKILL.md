---
name: mobile-issue-routing
description: Use authorized offline batches to route symptoms affecting both stores or plan translation overflow.
---

# Mobile incident desk

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/google-play-app-store-review-monitor/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Route symptoms affecting both stores

Count distinct tagged complaints per symptom in the same market and week. Route at least two on each platform to a joint investigation. Repeat after a patch to see which escalations remain. Counts cannot establish a shared cause. Required row fields: id android:int ios:int. Recipient: Engineering.

```sh
python3 google-play-app-store-review-monitor.py --case shared-issue --input actors/google-play-app-store-review-monitor/shared-issue.json
```

## Plan translation overflow

Use one row per language with outstanding translation counts and available slots. Reserve only the excess over capacity. Repeat when the staffing rota changes. Required row fields: id android:int ios:int capacity:int. Recipient: Localization.

```sh
python3 google-play-app-store-review-monitor.py --case translation-load --input actors/google-play-app-store-review-monitor/translation-load.json
```

[Actor](https://apify.com/erzia/google-play-app-store-review-monitor) · [Input and output metadata](https://apify.com/erzia/google-play-app-store-review-monitor/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~google-play-app-store-review-monitor/builds/default/openapi.json)

Published input fields: androidAppId, iosAppId, countries, limitPerStore, maxRating, previousSnapshot. Output links: summary, snapshot, reviews, csv. previousSnapshot is for a prior Actor snapshot. No current owner-export import is documented. Local rows and handoffs are independent of those contracts.
