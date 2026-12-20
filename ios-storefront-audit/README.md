# Compare App Store reviews without turning missing data into zero

Use the same app, rating filter, date range and sample size across storefronts. Separate review rows from completed app reports and errors. Group reviews by their own version field; a missing review version is not the current app version.

Example: US reports `reviewsCollected: 12`; GB reports `reviewsCollected: 0`; CA returns an error. The US sample has 12 matches, the GB sample has none and CA is unknown. These are sample counts, not ratings or proof that all reviews were collected.

[See Erzia Studio’s Apple App Store Reviews Scraper and its output fields](https://apify.com/erzia/appstore-reviews-scraper).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
