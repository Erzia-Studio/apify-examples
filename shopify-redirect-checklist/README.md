# Check Shopify migration redirects that end in HTTP 200

Export your Shopify redirects, then create two columns: `old_url` and `expected_url`. Convert paths into absolute URLs using the correct old and destination origins. Check the old URLs you are allowed to test. Join the checker’s results back to the map on the requested URL. Compare `finalUrl` with the expected destination; don’t strip query parameters unless that is an intentional rule for this migration.

Example: `/old-coffee → /products/coffee` (200): expected target. `/old-tea → /` (200): wrong target if you expected `/products/tea`. `/old-mugs → timeout`: unverified. A 200 tells you how the endpoint responded, not whether the destination was correct. The expected-vs-actual comparison is a separate step, not a feature of the actor.

## Try the audit without an account

**Check your own redirects.** [Download the local checker ZIP](https://raw.githubusercontent.com/Erzia-Studio/apify-examples/refs/heads/main/shopify-redirect-checklist/shopify-redirect-qa-local.zip), unzip it and open `index.html`. Compare your approved map with one full Dataset JSON export to catch wrong destinations even at HTTP 200. Both files stay in your browser.

Download the [offline demo ZIP](quick-demo/shopify-redirect-qa-demo.zip), unzip it, and open `index.html`. Reveal the five-link audit: one URL returns 200 at the wrong destination, one is correct, one is broken, and two are unverified. The demo uses synthetic data and makes no requests. See the [sample audit CSV](quick-demo/sample-audit.csv) for the findings.

## Open the ready-to-copy Apify example

[Check redirects after a site migration](https://apify.com/erzia/url-status-checker/examples/check-redirects-after-a-site-migration) opens the published Apify Example Task, not a blank Actor form. It has `GET` and **Only problems** off, so passing HTTP responses are included. Copy it, replace the demo URLs with pages you are authorized to check, and review pricing and your spending limit before pressing Start. Opening the example does not run your audit.

**Start with 20 URLs.** Keep your approved target map offline and use the same 20 authorized old URLs for the first scan and the recheck after fixes. At the [listed event rate](https://apify.com/erzia/url-status-checker/pricing) of $0.50 per 1,000 checks, 20 billed checks would cost $0.01 per pass, or $0.02 for both passes. This is an illustration for billed checks, not a quote or invoice. Check the current rate and your run spending limit before starting. Export the full Dataset JSON for each pass and read the comparison report's `decision`: a successful CLI exit only means the report was generated. A 200 at the wrong URL is a real failure; 429, timeouts, duplicate or missing observations are unverified, not passes.

For the wrong-destination check, keep your approved map alongside the export. The ready-to-copy task returns the observed URL; the checklist or local comparison tool decides whether that destination is correct. Keep separate snapshots for the first release check and the recheck after fixes, rather than repeatedly running the entire map.

Check one checker export against your approved map without making any requests, or compare two exports to see what changed: [download the local comparison tool and sample files](compare-runs/README.md).

## Turn the comparison into a handoff sheet

In the [synthetic fixture](example.csv), columns B, C and D hold the expected URL, observed final URL and final HTTP status. Add a new column and use this formula in row 2, then fill it down:

```text
=IFERROR(IF(OR(B2="",C2=""),"unverified",IF(OR(VALUE(D2)=404,VALUE(D2)=410),"broken",IF(AND(VALUE(D2)>=200,VALUE(D2)<300),IF(EXACT(B2,C2),"expected","wrong_target"),"unverified"))),"unverified")
```

The six rows should give one `expected`, one `wrong_target`, two `broken`, and two `unverified`. Keep **Only problems** off in the Actor: otherwise a wrong destination that returns HTTP 200 can be missing from the results. The formula is meant for results where the status describes the **final** response. Do not treat an unfollowed redirect, a timeout, or a missing observed URL as a pass. Import URL columns as text, and check that each requested URL joins to exactly one observation before you apply the formula. Put duplicate or missing matches aside for review.

For a handoff, put `wrong_target` and `broken` in the fix list and keep the expected and actual URLs side by side. With a confirmed final response and a single matched row, HTTP 404 or 410 is `broken`; rate limits, server errors and incomplete checks stay `unverified` for a separate rerun. The comparison is case-sensitive; normalize the host in both lists first if you need to, but don't lowercase paths or discard query parameters by default.

[See Erzia Studio’s Bulk URL Status Checker](https://apify.com/erzia/url-status-checker).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).
