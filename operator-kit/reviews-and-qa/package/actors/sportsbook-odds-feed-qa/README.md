# Operator test feed reconciliation

Run after `python3 install.py "Installed tools"` from `operator-kit/reviews-and-qa`. Read stdout as a draft handoff. No action is sent.

## Prepare an authorized batch

Use **authorized operator test snapshots and delivery logs**. The Actor's rows Dataset JSON exposes `vertical`, `key`, `as_of`, `baseline`, `coverage` and `comparisons`. The [input example](actor-input.json) identifies `operator`, `region`, `event`, `market`, `selection`, `line` and `odds_format` within `key`. Neither decision can be reconstructed from the example prices. HOLD unavailable channels, ambiguous matches or missing log boundaries.

- **state-parity** — Join the full key at one synchronized capture instant. Map explicit source and replica lifecycle flags using the operator's state dictionary. A suspended source and active replica yield `paused` and `open`. Observation `status` is evidence availability. Never use it as lifecycle state. HOLD undocumented or closed states.
- **sequence-gap** — Read adjacent received sequence numbers from an ordered, unfiltered log in one stream and session. Enter one pair per stream per batch. A jump from 20 to 23 flags 21–22 for inspection. Verify unit increments are expected. HOLD resets, wraparound and filtered logs. Neither `observed_at` nor `evidence_id` is a sequence number.

Copy the matching fixture outside the installation. Replace its `rows` with your local records and point the corresponding command below at that copy using `--input`. Each synthetic line below belongs in a separate file, in case order.

**state-parity**

```json
{"authorized": true, "complete": true, "rows": [{"id": "market-a", "source": "paused", "replica": "open"}]}
```

**sequence-gap**

```json
{"authorized": true, "complete": true, "rows": [{"id": "stream-a", "previous": 20, "current": 23}]}
```

**HOLD** if permission is uncertain. Do not process the source. For permitted but partial data set `"complete": false` (exit 2, `incomplete`). Never fill unknown counts with zero. The CLI checks local fields only and cannot verify source coverage.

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
