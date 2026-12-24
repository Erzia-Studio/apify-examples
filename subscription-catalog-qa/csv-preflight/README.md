# Check a partner subscription price file before release

Your approved plan shows USD 49.00 per month. The partner copy shows the same amount per year. Before handing off the catalog, convert two authorized exports to the Catalog QA input and inspect the period difference. The example is offline until you choose to run the Actor.

## Try the sample

Requires Python 3.8 or newer; no third-party packages.

```sh
python catalog_adapter.py manifest.json approved.csv partner.csv > actor-input.json
```

Open [Subscription Catalog Price QA input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema). When you decide to run, check current pricing and limits and provide that JSON as its input. Keep both observations for the same plan. The expected comparison detects a billing period difference: an identical displayed amount is not an approval. An absent promotion field is not proof that no promotion exists. See the [separate locally verified Dataset-shaped example](../expected-output.json) for output and status semantics; it uses a different input.

## Use with your approved exports

- Prepare the **normalized training** columns `row_type,product_id,territory,amount,currency,start_date`. Set `row_type=regular_price` only for an active regular-price observation. This adapter does not import native RevenueCat, Stripe or Shopify files and does not apply price changes.
- Write an explicit product/territory → operator/plan/currency/period mapping on both sides. Compare one matching scope with compatible prices (including tax basis). Record when each file was captured. This example accepts monthly and annual plans only; it intentionally does not infer a period from a product name.
- Use one row per approved identity and capture the two exports within five minutes. The scope is limited to 500 planned identities per file. A duplicate, blank amount, future price, incompatible currency, missing mapped row or unmatched scope stops the adapter; it never produces a partial approval. A genuine zero is kept as zero.
- Store the outputs privately. This program uses only local files, sends no requests and does not run Apify or change a catalog.

Prepared by Erzia Studio with AI assistance. All identities and values in the fixture are synthetic.
