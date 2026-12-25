# iOS product feedback

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use only an already authorized, buyer-supplied iOS review file. The **reviews Dataset JSON** view documents `appId`, `country`, `reviewId`, `date`, `title`, `text` and `version`. If the buyer uses different headers, map equivalent fields privately. Select one storefront and interval, reconcile expected pages and errors and deduplicate by app and review ID. Have authorized staff read permitted original content privately. Omit source identifiers, authors and text from the CLI.

- **faq-gap** — Staff assign a topic per question. Count distinct reviews per topic as `mentions`. Check the current localized help index for `article`. Five reset questions and a verified absence yield the first row. An inaccessible index is unknown.
- **tag-audit** — Join two independent human coding sheets on the same review. Replace the key with an anonymous ID. Map the two explicit judgments to `first` and `second`. An access versus billing disagreement needs adjudication. Missing judgments cannot default to `other`. Neither case is automatic from Apple fields.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**faq-gap**

```json
{"authorized": true, "complete": true, "rows": [{"id": "reset", "mentions": 5, "article": "missing"}]}
```

**tag-audit**

```json
{"authorized": true, "complete": true, "rows": [{"id": "pair-2", "first": "access", "second": "billing"}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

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
