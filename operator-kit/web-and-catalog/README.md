# Four offline integrations

Run from this extracted folder with Python 3.10+ and a new destination. No dependencies, remote calls or credentials. The installer copies only package/. Keep the working directory for the commands below. Run python3 test.py for an independent temporary installation.

```sh
python3 install.py "My tools"
```

| Actor and cases (A) | Skill (B) | Installed CLI (C) | Handoff (D) | Verification |
|---|---|---|---|---|
| [url-status-checker](package/url-status-checker/README.md) · downloads / latency | [erzia-release-endpoints](package/skills/erzia-release-endpoints/SKILL.md) | [script](package/url-status-checker.py) | [Content operations](package/url-status-checker/downloads/expected.json) / [Performance engineering](package/url-status-checker/latency/expected.json) | 4/4 offline · contract inspected · live untested |
| [website-screenshot](package/website-screenshot/README.md) · devices / archive | [erzia-capture-custody](package/skills/erzia-capture-custody/SKILL.md) | [script](package/website-screenshot.py) | [Design operations](package/website-screenshot/devices/expected.json) / [Archive operations](package/website-screenshot/archive/expected.json) | 4/4 offline · contract inspected · live untested |
| [uk-visa-sponsors-by-industry](package/uk-visa-sponsors-by-industry/README.md) · routes / industry | [erzia-current-register-review](package/skills/erzia-current-register-review/SKILL.md) | [script](package/uk-visa-sponsors-by-industry.py) | [Research desk](package/uk-visa-sponsors-by-industry/routes/expected.json) / [Data stewardship](package/uk-visa-sponsors-by-industry/industry/expected.json) | 4/4 offline · contract inspected · live untested |
| [subscription-catalog-price-qa](package/subscription-catalog-price-qa/README.md) · ladder / refresh | [erzia-catalog-controls](package/skills/erzia-catalog-controls/SKILL.md) | [script](package/subscription-catalog-price-qa.py) | [Merchandising](package/subscription-catalog-price-qa/ladder/expected.json) / [Catalog operations](package/subscription-catalog-price-qa/refresh/expected.json) | 4/4 offline · contract inspected · live untested |

## Run all examples

```sh
python3 "My tools/url-status-checker.py" --case downloads --input "My tools/url-status-checker/downloads/local.json"
python3 "My tools/url-status-checker.py" --case latency --input "My tools/url-status-checker/latency/local.json"
python3 "My tools/website-screenshot.py" --case devices --input "My tools/website-screenshot/devices/local.json"
python3 "My tools/website-screenshot.py" --case archive --input "My tools/website-screenshot/archive/local.json"
python3 "My tools/uk-visa-sponsors-by-industry.py" --case routes --input "My tools/uk-visa-sponsors-by-industry/routes/local.json"
python3 "My tools/uk-visa-sponsors-by-industry.py" --case industry --input "My tools/uk-visa-sponsors-by-industry/industry/local.json"
python3 "My tools/subscription-catalog-price-qa.py" --case ladder --input "My tools/subscription-catalog-price-qa/ladder/local.json"
python3 "My tools/subscription-catalog-price-qa.py" --case refresh --input "My tools/subscription-catalog-price-qa/refresh/local.json"
```

JSON stdout contains REVIEW with a queue or CLEAR with an empty queue (exit 0). HOLD or INVALID returns exit 2. A repeated input gives the same report. No state or notifications are saved. Synthetic identities and .example addresses are placeholders. Input schemas and public Dataset documentation were reviewed against the linked Store pages and default builds. Nine separate request files passed inputSchema validation. The schema permits generic observation objects, so nested business rules remain unverified live. The only installation tested is the local Python package. Skills were checked structurally. No external agent client, paid run or service delivery was tested.

Compared with [main](https://github.com/Erzia-Studio/apify-examples/tree/46bc11b6a26e278119007ad0c36eb33cc2aa6cdb/growth-kit). The queues here apply independent local rules. They are synthetic examples of CLI output, separate from Actor responses.
