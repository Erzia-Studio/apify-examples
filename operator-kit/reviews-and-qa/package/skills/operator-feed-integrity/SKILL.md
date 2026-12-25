---
name: operator-feed-integrity
description: Use authorized offline batches to reconcile suspension states across systems or locate missing sequence ranges.
---

# Operator test feed reconciliation

Choose when the user requests one of the two local decisions below. Decline live collection, inferred permissions, personal data, external delivery and paid runs. Budget is zero dollars and zero network requests. Do not treat the authorization flag as proof of rights.

1. Confirm permission, matching scope and completeness. Default to synthetic preview. Stop if rights are unclear.
2. Locate the installed package root two directories above this file. Use the [guide](../../actors/sportsbook-odds-feed-qa/README.md) for record rules. Run the relevant command below from that root only with the supplied preview file or an explicitly authorized replacement.
3. Inspect status and checked count before sharing a draft with the requester. Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Reconcile suspension states across systems

Use a matched test market ID and simultaneous snapshots under one operator and region. Compare the source state with its replica. Repeat after a replay to check propagation. Required row fields: id source:open|paused replica:open|paused. Recipient: Feed QA.

```sh
python3 sportsbook-odds-feed-qa.py --case state-parity --input actors/sportsbook-odds-feed-qa/state-parity.json
```

## Locate missing sequence ranges

Use adjacent observed sequence numbers for each distinct test stream within one uninterrupted session. Expect increments of one. Reversed or reset counters invalidate the batch. Repeat after authorized backfill. Required row fields: id previous:int current:int. Recipient: Data engineering.

```sh
python3 sportsbook-odds-feed-qa.py --case sequence-gap --input actors/sportsbook-odds-feed-qa/sequence-gap.json
```

[Actor](https://apify.com/erzia/sportsbook-odds-feed-qa) · [Input and output metadata](https://apify.com/erzia/sportsbook-odds-feed-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~sportsbook-odds-feed-qa/builds/default/openapi.json)

Published input fields: observations, asOf, maxAge, maxSkew, offlineQa. Output links: rows. No offlineQa nested mapping is assumed. Authorized operator test snapshots only. No collection, pricing advice or betting decisions. Local rows and handoffs are independent of those contracts. Inspect actor-input.json separately. It matches the synthetic Store prefill. OpenAPI checks the envelope only. Never use it as CLI input.
