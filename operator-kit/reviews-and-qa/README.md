# Six offline decision tools

Start in this directory with Python 3.9+.

```sh
python3 verify.py
python3 install.py "Installed tools"
```

Keep the same working directory for each linked guide. The destination must be new. Installation copies only the package manifest entries. To move the installation, adjust both paths in each command. No external service, credentials, third-party runtime or scheduled work. All data is synthetic. Use only authorized, de-identified records. Telegram examples stay synthetic.

## Acceptance matrix

A covers two buyer cases, B the skill file, C the installed CLI, D the role-specific output. Each row is 4/4 offline. Skill checks cover structure only. Public Input, Output and OpenAPI metadata reviewed against [main at 46bc11b](https://github.com/Erzia-Studio/apify-examples/tree/46bc11b6a26e278119007ad0c36eb33cc2aa6cdb/growth-kit). No live integration or external AI client was tested.

| Guide and commands | A · inputs | B · skill | C · CLI | D · handoffs |
|---|---|---|---|---|
| [Mobile incident desk](package/actors/google-play-app-store-review-monitor/README.md) | [shared-issue](package/actors/google-play-app-store-review-monitor/shared-issue.json) · [translation-load](package/actors/google-play-app-store-review-monitor/translation-load.json) | [mobile-issue-routing](package/skills/mobile-issue-routing/SKILL.md) | [Python](package/google-play-app-store-review-monitor.py) | [Engineering](package/actors/google-play-app-store-review-monitor/shared-issue.expected.json) · [Localization](package/actors/google-play-app-store-review-monitor/translation-load.expected.json) |
| [Android support operations](package/actors/googleplay-reviews-scraper/README.md) | [rating-recovery](package/actors/googleplay-reviews-scraper/rating-recovery.json) · [device-sample](package/actors/googleplay-reviews-scraper/device-sample.json) | [android-support-audit](package/skills/android-support-audit/SKILL.md) | [Python](package/googleplay-reviews-scraper.py) | [Customer care](package/actors/googleplay-reviews-scraper/rating-recovery.expected.json) · [Device lab](package/actors/googleplay-reviews-scraper/device-sample.expected.json) |
| [iOS product feedback](package/actors/appstore-reviews-scraper/README.md) | [faq-gap](package/actors/appstore-reviews-scraper/faq-gap.json) · [tag-audit](package/actors/appstore-reviews-scraper/tag-audit.json) | [ios-editorial-audit](package/skills/ios-editorial-audit/SKILL.md) | [Python](package/appstore-reviews-scraper.py) | [Documentation](package/actors/appstore-reviews-scraper/faq-gap.expected.json) · [Research](package/actors/appstore-reviews-scraper/tag-audit.expected.json) |
| [Telegram planning](package/actors/telegram-channel-analytics/README.md) | [format-mix](package/actors/telegram-channel-analytics/format-mix.json) · [counter-coverage](package/actors/telegram-channel-analytics/counter-coverage.json) | [telegram-editorial-mix](package/skills/telegram-editorial-mix/SKILL.md) | [Python](package/telegram-channel-analytics.py) | [Editorial planner](package/actors/telegram-channel-analytics/format-mix.expected.json) · [Analytics](package/actors/telegram-channel-analytics/counter-coverage.expected.json) |
| [Offer lifecycle review](package/actors/casino-offer-qa/README.md) | [expiry-check](package/actors/casino-offer-qa/expiry-check.json) · [revision-proof](package/actors/casino-offer-qa/revision-proof.json) | [offer-lifecycle-audit](package/skills/offer-lifecycle-audit/SKILL.md) | [Python](package/casino-offer-qa.py) | [Content operations](package/actors/casino-offer-qa/expiry-check.expected.json) · [Release QA](package/actors/casino-offer-qa/revision-proof.expected.json) |
| [Operator test feed reconciliation](package/actors/sportsbook-odds-feed-qa/README.md) | [state-parity](package/actors/sportsbook-odds-feed-qa/state-parity.json) · [sequence-gap](package/actors/sportsbook-odds-feed-qa/sequence-gap.json) | [operator-feed-integrity](package/skills/operator-feed-integrity/SKILL.md) | [Python](package/sportsbook-odds-feed-qa.py) | [Feed QA](package/actors/sportsbook-odds-feed-qa/state-parity.expected.json) · [Data engineering](package/actors/sportsbook-odds-feed-qa/sequence-gap.expected.json) |
