# Check Shopify migration redirects that end in HTTP 200

Export your Shopify redirects, then create two columns: `old_url` and `expected_url`. Convert paths into absolute URLs using the correct old and destination origins. Check the old URLs you are allowed to test. Join the checker’s results back to the map on the requested URL. Compare `finalUrl` with the expected destination; don’t strip query parameters unless that is an intentional rule for this migration.

Example: `/old-coffee → /products/coffee` (200): expected target. `/old-tea → /` (200): wrong target if you expected `/products/tea`. `/old-mugs → timeout`: unverified. A 200 tells you how the endpoint responded, not whether the destination was correct. The expected-vs-actual comparison is a separate step, not a feature of the actor.

## Turn the comparison into a handoff sheet

In the [synthetic fixture](example.csv), columns B, C and D hold the expected URL, observed final URL and final HTTP status. Add a new column and use this formula in row 2, then fill it down:

```text
=IF(OR(B2="",C2="",NOT(IFERROR(AND(VALUE(D2)>=200,VALUE(D2)<300),FALSE))),"unverified",IF(EXACT(B2,C2),"expected","wrong_target"))
```

The fixture should give one row of each kind: `expected`, `wrong_target`, and `unverified`. The formula is meant for results where the status describes the **final** response. Do not treat an unfollowed redirect, a timeout, or a missing observed URL as a pass. Import URL columns as text, and check that each requested URL joins to exactly one observation before you apply the formula. Put duplicate or missing matches aside for review.

For a handoff, start with the `wrong_target` rows and keep the expected and actual URLs side by side. Keep `unverified` in a separate rerun queue. The comparison is case-sensitive; normalize the host in both lists first if you need to, but don't lowercase paths or discard query parameters by default.

[See Erzia Studio’s Bulk URL Status Checker](https://apify.com/erzia/url-status-checker).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
