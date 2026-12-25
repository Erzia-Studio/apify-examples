# Operator test feed reconciliation

Run after `python3 install.py "Installed tools"` from the extracted six-v2 root. Read stdout as a draft handoff. No action is sent.

## Record rules

Set authorized and complete to true only for a permitted complete batch. Supply 1–1000 rows. Each id is an anonymous local key. Labels use 1–40 lowercase ASCII letters, digits or hyphens. Integers range from 0 to 1,000,000,000 inclusive unless further restricted. Vertical bars separate allowed choices. Extra fields and repeated IDs invalidate the batch.

## Reconcile suspension states across systems

Use a matched test market ID and simultaneous snapshots under one operator and region. Compare the source state with its replica. Repeat after a replay to check propagation.

Fields: id and source:open|paused replica:open|paused. The example sends item-a to the Feed QA queue for “inspect state propagation”. Item-b needs no action.

```sh
python3 "Installed tools/sportsbook-odds-feed-qa.py" --case state-parity --input "Installed tools/actors/sportsbook-odds-feed-qa/state-parity.json"
```

[Fixture](state-parity.json) · [Expected handoff](state-parity.expected.json)

## Locate missing sequence ranges

Use adjacent observed sequence numbers for each distinct test stream within one uninterrupted session. Expect increments of one. Reversed or reset counters invalidate the batch. Repeat after authorized backfill.

Fields: id and previous:int current:int. The example sends item-a to the Data engineering queue for “inspect sequence”. Item-b needs no action.

```sh
python3 "Installed tools/sportsbook-odds-feed-qa.py" --case sequence-gap --input "Installed tools/actors/sportsbook-odds-feed-qa/sequence-gap.json"
```

[Fixture](sequence-gap.json) · [Expected handoff](sequence-gap.expected.json)

Review the queue manually for status review. Clear means no rule fired on the supplied sample. Both exit 0. Hold the whole batch on incomplete (missing values or partial coverage), invalid (format, ranges or duplicates) or blocked (permission absent). These exit 2. Correct upstream data before retrying. Replaying identical input returns identical JSON. Replace the previous draft rather than appending duplicate work.

## Contract boundary

[Actor](https://apify.com/erzia/sportsbook-odds-feed-qa) · [Input and output metadata](https://apify.com/erzia/sportsbook-odds-feed-qa/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~sportsbook-odds-feed-qa/builds/default/openapi.json)

Published input fields: observations, asOf, maxAge, maxSkew, offlineQa. Output links: rows. No offlineQa nested mapping is assumed. Authorized operator test snapshots only. No collection, pricing advice or betting decisions. Local rows and handoffs are independent of those contracts. Inspect actor-input.json separately. It matches the synthetic Store prefill. OpenAPI checks the envelope only. Never use it as CLI input.
