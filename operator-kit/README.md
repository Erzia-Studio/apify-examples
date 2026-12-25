# Erzia Studio operator kit: 20 offline examples for 10 Apify Actors

Run two synthetic examples per Actor. Each guide links to the matching Agent Skill, a local Python CLI, and two expected reports. These tools analyze local data: they do not start Actors, send alerts, or need an Apify token.

| Actor | Example jobs |
| --- | --- |
| [URL Status Checker](web-and-catalog/package/url-status-checker/) | Verify download content types; review latency changes |
| [Website Screenshot](web-and-catalog/package/website-screenshot/) | Check capture timing across devices; verify archived image bytes |
| [UK Visa Sponsors by Industry](web-and-catalog/package/uk-visa-sponsors-by-industry/) | Flag route and industry records for review in a current extract |
| [Subscription Catalog Price QA](web-and-catalog/package/subscription-catalog-price-qa/) | Spot tier inversions and stale price observations |
| [Combined Reviews Monitor](reviews-and-qa/package/actors/google-play-app-store-review-monitor/) | Route shared platform issues and size localization queues |
| [Google Play Reviews](reviews-and-qa/package/actors/googleplay-reviews-scraper/) | Recheck rating recovery and find device sample gaps |
| [Apple App Store Reviews](reviews-and-qa/package/actors/appstore-reviews-scraper/) | Find FAQ gaps and inconsistent labels |
| [Telegram Channel Analytics](reviews-and-qa/package/actors/telegram-channel-analytics/) | Review publishing formats and counter coverage on synthetic data |
| [Casino Offer QA](reviews-and-qa/package/actors/casino-offer-qa/) | Flag expired offer terms and mismatched revisions in authorized snapshots |
| [Sportsbook Odds Feed QA](reviews-and-qa/package/actors/sportsbook-odds-feed-qa/) | Audit status parity and gaps in a synthetic test feed |

## Use your own data

Open the guide for your Actor above and look for the section on adapting an export or preparing an authorized batch. It explains which fields come from the source, which need a separate baseline or manual label, and when to stop on incomplete data. None of these CLIs treats a raw Dataset JSON file as ready-to-run input.

## Quickstart

Use Python 3.10 or later. From the repository root:

```bash
cd operator-kit/web-and-catalog
python3 install.py "My tools"
python3 "My tools/url-status-checker.py" --case latency --input "My tools/url-status-checker/latency/local.json"
```

For the other six Actors, start in [reviews-and-qa](reviews-and-qa/) and follow its separate installer and commands. Always install to a new directory. Both installers use the standard library; neither downloads anything.

Skills work with the installed local kit: keep the skill, case files and Python CLI together in the layout produced by the installer. Copying only a SKILL.md directory is not a complete installation. Metadata was structurally verified; external AI-client installation was not tested. Where an Actor-input example is included, it is separate from the local fixture and has not been run against the live service. Use only data you are allowed to process. See [the QA recipes](../growth-kit/) for the earlier examples and n8n workflow.
