# Integration notes

**Python and CSV.** Read `example.csv` with Python’s standard `csv.DictReader`, keeping IDs and company numbers as strings. Preserve empty fields. For a Shopify handoff, compare final and expected URLs only when both are present and the check did not fail. Keep timeouts unverified.

**n8n.** Prototype with a manual trigger and synthetic input. For the combined review monitor, process the returned rows independently from the snapshot. Promote `SNAPSHOT` only after successful downstream delivery and a true `snapshotReady`; otherwise keep the last known baseline. Repeated deliveries can contain previously charged rows. This is a recipe, not an importable template.

**Make.** Begin with synthetic JSON and a parser plus separate complete, partial and error routes. Do not connect an actual actor or enable a schedule to try the example. No live blueprint or service account is provided.

**Zapier.** Where the existing trigger exposes the necessary fields, one Finished Actor Run event can create one run-level log entry. It does not create a spreadsheet row per dataset result or download files. Check plan and connection requirements before use.

Never commit tokens, account exports, private `SNAPSHOT` objects or customer data.
