# iOS product feedback

Run after `python3 install.py "Installed tools"` from the extracted six-v2 root. Read stdout as a draft handoff. No action is sent.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Identify recurring questions missing from help

Group manually tagged questions by topic for one storefront. Draft an article for five or more questions without coverage. Repeat after the help center refresh.

Fields: id and mentions:int article:present|missing. The example sends item-a to the Documentation queue for “draft help entry”. Item-b needs no action.

```sh
python3 "Installed tools/appstore-reviews-scraper.py" --case faq-gap --input "Installed tools/actors/appstore-reviews-scraper/faq-gap.json"
```

[Fixture](faq-gap.json) · [Expected handoff](faq-gap.expected.json)

## Resolve disagreements between two coding passes

Use two independent manual tags per anonymized review. Resolve conflicting labels before publishing counts. Repeat when the coding guide changes.

Fields: id and first:billing|access|other second:billing|access|other. The example sends item-a to the Research queue for “adjudicate”. Item-b needs no action.

```sh
python3 "Installed tools/appstore-reviews-scraper.py" --case tag-audit --input "Installed tools/actors/appstore-reviews-scraper/tag-audit.json"
```

[Fixture](tag-audit.json) · [Expected handoff](tag-audit.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/appstore-reviews-scraper) · [Input and output metadata](https://apify.com/erzia/appstore-reviews-scraper/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~appstore-reviews-scraper/builds/default/openapi.json)

Published input fields: apps, countries, maxReviewsPerApp, minRating, maxRating, dateFrom, includeAppInfo, reviewEvidence. Output links: reviews, apps. apps and countries select targets. reviewEvidence is an output option. No owner-export import is documented. Local rows and handoffs are independent of those contracts.
