# Offer lifecycle review

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use buyer-authorized **offer snapshots and the approval register**. The Actor's rows Dataset JSON exposes `vertical`, `key`, `as_of`, `baseline`, `coverage` and `comparisons`. The [input example](actor-input.json) uses `key.operator`, `key.region`, `key.offer`, `channel`, `observed_at` and `status` inside each observation. Match those dimensions to one approved placement and cutoff. The report time `as_of` cannot replace capture time. HOLD unavailable evidence, unverified coverage or conflicting revisions.

- **expiry-check** — Take the exclusive expiry from approved terms and actual capture from the snapshot log. Convert both to exact whole hours from one UTC origin. HOLD fractional offsets without rounding. Enter `display` from explicit placement evidence. A visible placement captured at 14:00 after a noon expiry on the same UTC day is two hours overdue. An unavailable channel cannot establish hidden status.
- **revision-proof** — Enter `approved` from the release register and `recorded` from the snapshot's explicit revision marker. An observed r2 against approved r4 requires review. Preserve distinct tokens through a private one-to-one mapping. Neither the revision nor visibility follows from a deposit amount or evidence ID.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**expiry-check**

```json
{"authorized": true, "complete": true, "rows": [{"id": "slot-a", "expiryHour": 12, "captureHour": 14, "display": "visible"}]}
```

**revision-proof**

```json
{"authorized": true, "complete": true, "rows": [{"id": "slot-b", "approved": "r4", "recorded": "r2"}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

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
