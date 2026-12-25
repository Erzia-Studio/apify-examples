---
name: android-support-audit
description: Use authorized offline batches to reopen unresolved low ratings after a fix or fill device testing gaps.
---

# Android support operations

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/googleplay-reviews-scraper/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Reopen unresolved low ratings after a fix

Use matched, anonymous before and after star pairs for reviews initially rated one or two. Recheck those still below three after each fix. A rating shift does not prove resolution. Required row fields: id before:int after:int. Recipient: Customer care.

```sh
python3 googleplay-reviews-scraper.py --case rating-recovery --input actors/googleplay-reviews-scraper/rating-recovery.json
```

## Fill device testing gaps

For each device class flagged in authorized Android feedback, compare completed reproductions with a planned positive test quota. Repeat after lab sessions to allocate remaining tests. Required row fields: id observed:int target:int. Recipient: Device lab.

```sh
python3 googleplay-reviews-scraper.py --case device-sample --input actors/googleplay-reviews-scraper/device-sample.json
```

[Actor](https://apify.com/erzia/googleplay-reviews-scraper) · [Input and output metadata](https://apify.com/erzia/googleplay-reviews-scraper/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~googleplay-reviews-scraper/builds/default/openapi.json)

Published input fields: apps, country, language, maxReviewsPerApp, sort, minRating, maxRating, dateFrom, onlyNew, stateStoreName, includeAppInfo, reviewEvidence. Output links: reviews, apps. apps selects targets. reviewEvidence saves emitted data. No owner-export import is documented. Local rows and handoffs are independent of those contracts.
