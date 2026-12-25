# Erzia Studio · Apify examples

Choose a task below. Open the guide and inspect its synthetic example first; you don't need to run an Actor to follow the walkthrough. Where a prefilled example is available, the Store link opens it directly. Opening the example does not start an audit.

[See ten buyer tasks with downloadable input and expected decisions](buyer-tasks/README.md). The examples can be reviewed without running an Actor.

| What you want to do | Walkthrough and fixture | Actor on Apify Store |
| --- | --- | --- |
| Triage low-star Android reviews after a release | [Guide](google-play-release-triage/README.md). One app, one locale; keep ratings in the baseline and filter downstream. | [Open Actor](https://apify.com/erzia/googleplay-reviews-scraper) |
| Compare Apple App Store storefronts | [Guide](ios-storefront-audit/README.md). One app and the same filters across two storefronts. Separate an empty sample from an error. | [Open Actor](https://apify.com/erzia/appstore-reviews-scraper) |
| Track what changed across Android and iOS | [Guide](mobile-review-snapshots/README.md). Start with a fixed scope; save the whole snapshot only after complete delivery. | [Open Actor](https://apify.com/erzia/google-play-app-store-review-monitor) |
| Check redirects after a Shopify migration | [Guide](shopify-redirect-checklist/README.md). Start with a few URLs you control and compare each final URL with your redirect map. | [Open prefilled redirect example](https://apify.com/erzia/url-status-checker/examples/check-redirects-after-a-site-migration) |
| Hand off screenshots after a web release | [Guide](screenshot-release-handoff/README.md). Use a fixed viewport and flag partial stabilization for review. | [Open Actor](https://apify.com/erzia/website-screenshot) |
| Attach evidence to a UK employer match | [Guide](uk-employer-register-check/README.md). Start with a legal name or Companies House number; keep the source dates. | [Open prefilled Companies House example](https://apify.com/erzia/uk-visa-sponsors-by-industry/examples/check-uk-visa-sponsorship-by-companies-house-number) |
| Catch subscription price and billing-period mismatches | [Guide and sample](subscription-catalog-qa/README.md). Compare authorized catalog exports; keep incomplete rows separate from matches. | [Open Actor input](https://apify.com/erzia/subscription-catalog-price-qa/input-schema) |

**Using n8n?** [Check Shopify migration readiness from two redirect exports](shopify-redirect-checklist/n8n-acceptance/README.md). Import the workflow and preview the audit and repair CSVs without running an Actor.

[Ten QA recipes with offline demos](growth-kit/README.md): release reviews, mobile screenshots, employer rechecks, and storefront and feed validation. Every recipe includes a synthetic input and expected result.

[Operator kit: 20 offline scenarios for all 10 Actors](operator-kit/README.md). Includes local Python tools, Agent Skills, inputs, and expected reports.

Before trying a live run, check pricing and your account limits. Keep the first input small. Nothing in this repository runs an Actor automatically.

[Integration notes](integrations/README.md). Prepared by Erzia Studio with AI assistance.
