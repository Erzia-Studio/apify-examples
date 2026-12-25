# Catch partner subscription price and billing-period mismatches

Your approved catalog says $49 per month. The partner export says $54. A second plan has the same amount but switched from monthly to annual. Before a pricing release, check both differences without treating a monthly amount as an annual one.

[Open the Actor input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema) · [Copy the sample JSON](input.json) · [Inspect the expected output without running](expected-output.json)

Use this when a signed-off price list goes to a partner and you need a release decision. Start with the sample, then reuse the same check at the next tariff change or partner handoff; an empty or partial comparison is not approval.

1. Open [Subscription Catalog Price QA](https://apify.com/erzia/subscription-catalog-price-qa). Copy `asOf` and `observations` from the synthetic [input.json](input.json) into the corresponding Input fields. The sample is normalized JSON, not a CSV upload.

2. Before starting, review the [Actor’s current pricing](https://apify.com/erzia/subscription-catalog-price-qa/pricing) and set a run spending limit. The listed events are $0.002 per start plus $0.001 per billed result. For example, one start and three billed results total $0.005 in Actor events. The synthetic output below is not a billing receipt.

3. After a complete run, open the Dataset and inspect `comparisons.partner_catalog`. US Pro flags `regular_price`; GB Pro flags `billing_period` and leaves `regular_price` unknown. US Starter shows no detected differences but remains incomplete because promotion fields were omitted. Incomplete does not mean approved.

4. To repeat for your next pricing release, replace the sample with two authorized, normalized exports and set `asOf` to the report time. Keep operator, region and plan identifiers aligned; review each unknown field before relying on the report.

The Actor compares observations you supply. It does not fetch partner websites, convert currencies, or apply edits to a catalog. The included output is from a local test of the same input, not a cloud run.

[Convert two authorized CSV exports to an Actor input](csv-preflight/README.md) with the offline preflight adapter and synthetic fixture.
