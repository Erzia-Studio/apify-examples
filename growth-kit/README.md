# Ten QA recipes for app releases, websites, and data feeds

Pick a job below. Run the guide’s Python command or the n8n fixture demo on synthetic data and compare the reported result with the expected file. No Apify token, network call, paid run, or external package is required. The related Actor links are optional; some local fixture formats are not Actor inputs.

| Job | What the example returns |
| --- | --- |
| [Catch weekly redirect regressions](weekly-redirects/) | Inactive n8n template with a zero-network demo and simulated Slack rejection |
| [Prioritize app complaints after release](release-share/) | Low-star share by platform and a baseline to keep or replace |
| [Find recurring Android problems by build](android-regression/) | Tagged symptoms worth reproducing |
| [Find unanswered iOS complaints by version](ios-reply-queue/) | Reply queue by build |
| [Hand off mobile checkout screenshots](mobile-release/) | Design review or QA escalation from capture metadata |
| [Assign UK sponsor-register rechecks](register-watch/) | A dated employer shortlist for manual verification |
| [Measure views gained after day one](telegram-paired-growth/) | Anonymous paired counts at 24 and 72 hours |
| [Catch localized offer-currency mismatches](offer-currency/) | Issues in authorized offer snapshots |
| [Gate a test feed before staging](feed-batch/) | Stale, missing, and duplicate operator deliveries |
| [Route regional storefront price corrections](storefront-queue/) | CSV of currency, price, and period mismatches |

For a separate n8n example, see [the Shopify migration acceptance workflow](../shopify-redirect-checklist/n8n-acceptance/) for comparing two existing redirect exports offline.

## Verify all recipes

From the repository root:

```sh
python3 growth-kit/verify-web.py
for test in growth-kit/*/verify.py; do python3 "$test"; done
```
