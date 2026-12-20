# Triage Google Play reviews after a release

A low-star review with no app version belongs in the triage queue, not in the release regression count. Start with one public app and one locale. Keep the same scope and named state store for each sequential run. The first run establishes a billable baseline. Collect across star ratings, then filter to 1–2 stars downstream so a review that drops from four stars to two can be compared against its baseline.

Example: A changes from 4★ to 2★ on version 2.4.1. Route it to the 2.4.1 queue. B is new at 1★ with no version. Route it to the unknown queue. An edit here is a detected text or rating change in the recent sample, not a reply-only change or a complete audit of the feed.

[See Erzia Studio’s Google Play Reviews Scraper and check Pricing before running](https://apify.com/erzia/googleplay-reviews-scraper).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
