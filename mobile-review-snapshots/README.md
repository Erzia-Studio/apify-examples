# Compare Android and iOS reviews without losing your baseline

Keep app IDs, country order and rating filter fixed. Run once to establish a baseline, then read `SUMMARY`. When `snapshotReady` is true and delivery is complete, save the entire `SNAPSHOT`. Pass it in as `previousSnapshot` on the next run. A static schedule that never updates that input keeps comparing against the same baseline.

Example: Android returns one edited row and iOS reports `source_error`. Route the Android row for review, mark iOS incomplete and keep the previous snapshot. Do not report “no iOS changes.” Retries can redeliver previously charged rows; deduplicate deliveries in your own workflow. This compares recent public samples, not complete store histories.

## Check coverage before you advance the snapshot

A shorter export and a failed export need different notes in a release report. Check each requested storefront in `SUMMARY.sources` before you report a change count.

| Source status | What you know | What to put in the report |
| --- | --- | --- |
| `limit` | The source reached the requested count. | Report the observed sample. It is not the store's full history. |
| `short_feed` | The source returned fewer valid reviews than requested. | Report the smaller sample and its coverage. |
| `empty` | This source returned no valid reviews in the sample. | Say that the sample was empty, not that the app has no reviews. |
| `source_error` | The source request failed. | Mark coverage unknown. Do not record zero changes. |

If you're writing rows into a database, use `(store, appId, reviewId)` as the row key. Update that row when the content changes; don't drop every delivery with an ID you have seen before. If a retry delivers the same row again, handle it without adding another row. Don't delete rows just because they aren't in a recent sample.

Read back the rows you expected to save, then advance the baseline only when delivery is complete and `snapshotReady` is true. Otherwise keep the previous snapshot. In the synthetic example below, Android goes to review, iOS is unknown, and the saved baseline stays where it was.

## Run the two-store example

[Open the prefilled example on Apify](https://apify.com/erzia/google-play-app-store-review-monitor/examples/track-new-edited-app-reviews). It checks up to 50 recent US reviews per store. At the listed rates and default memory, saving 100 reviews costs $0.0075; a repeat that saves no changes costs $0.0005. Before using this as a baseline, check `SUMMARY.snapshotReady`. If a storefront reaches its requested review limit, the run can return rows without producing a `SNAPSHOT`. Keep the previous complete snapshot if you have one; otherwise treat the run as a one-off sample. The CSV below shows the output format; use the Actor's Input form to run the example.

[See Erzia Studio’s Google Play & App Store Reviews monitor](https://apify.com/erzia/google-play-app-store-review-monitor).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
