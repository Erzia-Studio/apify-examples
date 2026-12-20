# Compare Android and iOS reviews without losing your baseline

Keep app IDs, country order and rating filter fixed. Run once to establish a baseline, then read `SUMMARY`. When `snapshotReady` is true and delivery is complete, save the entire `SNAPSHOT`. Pass it in as `previousSnapshot` on the next run. A static schedule that never updates that input keeps comparing against the same baseline.

Example: Android returns one edited row and iOS reports `source_error`. Route the Android row for review, mark iOS incomplete and keep the previous snapshot. Do not report “no iOS changes.” Retries can redeliver previously charged rows; deduplicate deliveries in your own workflow. This compares recent public samples, not complete store histories.

[See Erzia Studio’s Google Play & App Store Reviews monitor](https://apify.com/erzia/google-play-app-store-review-monitor).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
