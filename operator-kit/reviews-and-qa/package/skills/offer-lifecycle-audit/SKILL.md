---
name: offer-lifecycle-audit
description: Use authorized offline batches to identify terms still displayed after expiry or check evidence against approved revision ids.
---

# Offer lifecycle review

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/casino-offer-qa/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Identify terms still displayed after expiry

Use one approved offer revision per row with hours since the same UTC test origin. Flag visibility at or after the exclusive expiry. Repeat on the next authorized snapshot after removal. Required row fields: id expiryHour:int captureHour:int display:visible|hidden. Recipient: Content operations.

```sh
python3 casino-offer-qa.py --case expiry-check --input actors/casino-offer-qa/expiry-check.json
```

## Check evidence against approved revision IDs

Match a signed-off revision tag with the observed tag per placement in one region. Repeat after a content sync. Matching tags alone cannot establish content accuracy. Required row fields: id approved:id recorded:id. Recipient: Release QA.

```sh
python3 casino-offer-qa.py --case revision-proof --input actors/casino-offer-qa/revision-proof.json
```

[Actor](https://apify.com/erzia/casino-offer-qa) · [Input and output metadata](https://apify.com/erzia/casino-offer-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~casino-offer-qa/builds/default/openapi.json)

Published input fields: observations, asOf, maxAge, maxSkew, enableTimeline, coverage, approvedTerms. Output links: rows. The optional approvedTerms object has no confirmed mapping for these local fields. Use only authorized test snapshots. No legal assessment or live collection. Local rows and handoffs are independent of those contracts. Inspect actor-input.json separately. It matches the synthetic Store prefill. OpenAPI checks the envelope only. Never use it as CLI input.
