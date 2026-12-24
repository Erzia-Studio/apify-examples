# Ten checks to make before you approve an export or release

A successful run is not the same thing as an all-clear. A redirect can return 200 and land on the wrong page. A PNG can exist despite incomplete rendering. A missing price or review is not a zero. The [downloadable examples](examples.json) show both the input and the next action for ten recurring jobs.

| When to use it | What the example tells you to do |
| --- | --- |
| **URL Status Checker:** after a Shopify migration | Send a wrong destination to the fix list even when its final status is 200. The comparison uses an approved map outside the Actor. [Full checklist](../shopify-redirect-checklist/README.md) · [Prefilled Apify example](https://apify.com/erzia/url-status-checker/examples/check-redirects-after-a-site-migration) |
| **Combined Reviews Monitor:** before sending a release digest | Keep the previous snapshot if either source failed, even if the other produced rows. Work only with exports you are authorized to process. [Read the fixture offline](examples.json) |
| **UK Visa Sponsors:** when screening an employer shortlist | Keep an unmatched employer unresolved if the page is partial. Finish paging the same edition before drawing conclusions. Presence in the register does not confirm sponsorship for a particular vacancy. [Full checklist](../uk-employer-register-check/README.md) · [Actor](https://apify.com/erzia/uk-visa-sponsors-by-industry) |
| **Google Play Reviews:** after an Android release | Send a review edited from four stars to two, with no version, to the unknown-version queue. Do not attribute it to the latest release. Use only an authorized export. [Read the fixture offline](examples.json) |
| **Apple App Store Reviews:** when comparing storefronts | Report 12 in the observed US sample, zero in the completed GB sample and unknown for the failed CA source. Use only an authorized export. [Read the fixture offline](examples.json) |
| **Website Screenshot:** for release evidence | Put partial stabilization in manual review even if a PNG exists. Start with one page you own or are permitted to check. [Full checklist](../screenshot-release-handoff/README.md) · [Actor](https://apify.com/erzia/website-screenshot) |
| **Telegram Channel Analytics:** for an owner's weekly channel report | Report 42 visible views across one measured post out of two; leave unique reach unknown. This is an offline owner-export example, not instructions to collect data or a claim that the Actor imports arbitrary exports. [Read the fixture](examples.json) |
| **Casino Offer QA:** before publishing licensed-market terms | Compare the authorized normalized snapshots. Flag a minimum deposit of €30 against €20 and keep the unavailable channel unknown. This is a terms check, not a source collector. [Actor and input schema](https://apify.com/erzia/casino-offer-qa/input-schema) |
| **Sportsbook Odds Feed QA:** when checking a feed delivery | Compare the same event, market, selection and line. `1.90` and `1.9` agree; don't compare a capture fifteen minutes apart when your threshold is five. Synthetic snapshots only; the Actor does not fetch a live feed. [Actor and input schema](https://apify.com/erzia/sportsbook-odds-feed-qa/input-schema) |
| **Subscription Catalog Price QA:** before a tariff release | Flag a monthly-to-annual billing change even if the number is unchanged. Missing promotional fields do not pass the check. [Input and Dataset-shaped local result](../subscription-catalog-qa/README.md) · [Open Actor input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema) |

## Try without running an Actor

1. Open [examples.json](examples.json). Compare `decisionInput` with `expectedDecision` for your task. These are synthetic downstream fixtures; they are **not** raw Actor output or proof of a cloud run.
2. For the six cases with an `actorInput`, the example uses the names and types exposed by the Store. An input can pass the top-level schema while nested data still fails in the Actor. For review or Telegram examples with a null input, stay offline and use only data you are authorized to process.
3. `datasetTopLevelFields` lists the categories exposed in the stored public schema; null means the metadata inspected did not supply the fields. Do not treat names as a guarantee about nested types, column visibility or completed runs.
4. If you choose to run an Actor, check the card's pricing and account limits first. Replace reserved example domains with your own authorized test URLs. The QA examples compare supplied records and never contact the illustrated sources.

Prepared by Erzia Studio with AI assistance. All scenario records are synthetic; no customer data is included.
