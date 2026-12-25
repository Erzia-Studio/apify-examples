---
name: ios-editorial-audit
description: Use authorized offline batches to identify recurring questions missing from help or resolve disagreements between two coding passes.
---

# iOS product feedback

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/appstore-reviews-scraper/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Identify recurring questions missing from help

Group manually tagged questions by topic for one storefront. Draft an article for five or more questions without coverage. Repeat after the help center refresh. Required row fields: id mentions:int article:present|missing. Recipient: Documentation.

```sh
python3 appstore-reviews-scraper.py --case faq-gap --input actors/appstore-reviews-scraper/faq-gap.json
```

## Resolve disagreements between two coding passes

Use two independent manual tags per anonymized review. Resolve conflicting labels before publishing counts. Repeat when the coding guide changes. Required row fields: id first:billing|access|other second:billing|access|other. Recipient: Research.

```sh
python3 appstore-reviews-scraper.py --case tag-audit --input actors/appstore-reviews-scraper/tag-audit.json
```

[Actor](https://apify.com/erzia/appstore-reviews-scraper) · [Input and output metadata](https://apify.com/erzia/appstore-reviews-scraper/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~appstore-reviews-scraper/builds/default/openapi.json)

Published input fields: apps, countries, maxReviewsPerApp, minRating, maxRating, dateFrom, includeAppInfo, reviewEvidence. Output links: reviews, apps. apps and countries select targets. reviewEvidence is an output option. No owner-export import is documented. Local rows and handoffs are independent of those contracts.
