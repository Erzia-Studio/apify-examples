# Offer lifecycle review

Run after `python3 install.py "Installed tools"` from the extracted six-v2 root. Read stdout as a draft handoff. No action is sent.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Identify terms still displayed after expiry

Use one approved offer revision per row with hours since the same UTC test origin. Flag visibility at or after the exclusive expiry. Repeat on the next authorized snapshot after removal.

Fields: id and expiryHour:int captureHour:int display:visible|hidden. The example sends item-a to the Content operations queue for “review removal”. Item-b needs no action.

```sh
python3 "Installed tools/casino-offer-qa.py" --case expiry-check --input "Installed tools/actors/casino-offer-qa/expiry-check.json"
```

[Fixture](expiry-check.json) · [Expected handoff](expiry-check.expected.json)

## Check evidence against approved revision IDs

Match a signed-off revision tag with the observed tag per placement in one region. Repeat after a content sync. Matching tags alone cannot establish content accuracy.

Fields: id and approved:id recorded:id. The example sends item-a to the Release QA queue for “verify revision”. Item-b needs no action.

```sh
python3 "Installed tools/casino-offer-qa.py" --case revision-proof --input "Installed tools/actors/casino-offer-qa/revision-proof.json"
```

[Fixture](revision-proof.json) · [Expected handoff](revision-proof.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/casino-offer-qa) · [Input and output metadata](https://apify.com/erzia/casino-offer-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~casino-offer-qa/builds/default/openapi.json)

Published input fields: observations, asOf, maxAge, maxSkew, enableTimeline, coverage, approvedTerms. Output links: rows. The optional approvedTerms object has no confirmed mapping for these local fields. Use only authorized test snapshots. No legal assessment or live collection. Local rows and handoffs are independent of those contracts. Inspect actor-input.json separately. It matches the synthetic Store prefill. OpenAPI checks the envelope only. Never use it as CLI input.
