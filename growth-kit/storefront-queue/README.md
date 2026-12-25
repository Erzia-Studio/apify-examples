# Route storefront corrections by country

Which regional listings need a correction before rollout? Compare one approved catalog and one authorized storefront export (partner_catalog) per operator, country and plan. Use the same fresh batch within five minutes of report time. Supply a single intended billing period per key. Redirect stdout to a new CSV file to share the exception rows. US matches, GB has a currency mismatch and CA needs price and period review. A header alone means all supplied pairs agree. Missing fields stay unresolved. Local rules cover regular prices only, without promotions, tax conversion or FX. The CSV is produced here independently of Actor results.

From this directory run Python 3.10+ with no dependencies.

```sh
python3 review.py input.json
```

Compare stdout with expected.csv. The demo runs offline on synthetic records. Invalid batches exit with HOLD. Use only authorized records. Inspect actor-input.json separately as a request example for [subscription-catalog-price-qa](https://apify.com/erzia/subscription-catalog-price-qa). No Actor execution is required. Review access and charges before any live use.
