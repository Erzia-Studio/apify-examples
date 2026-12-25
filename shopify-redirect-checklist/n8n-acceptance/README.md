# Check a Shopify redirect migration in n8n

An old product URL can return HTTP 200 and still land on the wrong page. Compare two URL-check exports with your approved redirect map to decide whether the new site is ready for handoff.

## Try the synthetic example

1. Download [workflow.json](workflow.json) and import it into n8n. The workflow is inactive and has no credentials.
2. Run it manually with the sample data already filled in. Expect **FAIL**: one new issue and one still open, alongside one fix and three unverified comparisons. The new issue is a 200 response at the wrong destination.
3. Open the terminal node's **Binary** tab. Download the [full audit](sample-audit.csv) and the [repair queue](sample-repair-queue.csv). Unverified pages stay in the audit; they do not become repair tickets.

## Use it for a release

1. Use URLs you own or have permission to test. In [URL Status Checker](https://apify.com/erzia/url-status-checker/examples/check-redirects-after-a-site-migration), submit only the source URLs (`old_url`) from your approved map. Use **GET**, keep **Only problems** off, and check pricing and your budget before you start a run. Keep `expected_url` in the approved map in n8n: the workflow compares it with the observed `finalUrl` from each export. For example, check `https://old.example/products/red-shoe` in Apify; keep `https://new.example/products/red-sneaker` as its expected destination in the map.
2. In **Approved map and two snapshots**, replace the sample with your approved old URLs and expected destinations, then paste the two Dataset JSON exports. Give both snapshots the same map revision and distinct UTC capture times. Keep optional team labels and critical priorities if they help you route repairs.
3. Follow the terminal branch: **PASS** sends evidence to the release owner for signoff; **FAIL** identifies confirmed repairs; **HOLD** asks for missing evidence. Do not interpret a rate limit, duplicate or missing row as a clean check.

The n8n workflow compares exports you supply. It does not start Apify, fetch pages, send alerts or deploy anything. The included run uses synthetic data; no Apify charge is incurred by inspecting or running that demo. Separate Apify runs and n8n hosting may have their own costs.

Prepared by Erzia Studio with AI assistance.
