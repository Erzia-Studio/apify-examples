# Inspect the synthetic Store example offline

[actor-input.json](actor-input.json) reproduces the two prefilled fields from the [Store Input](https://apify.com/erzia/sportsbook-odds-feed-qa/input-schema). Its four observations and report time match the [published fixture](https://github.com/Erzia-Studio/apify-examples/blob/5145aa1f87cb4ebdd9ba9c3f668eaa251b532f96/buyer-tasks/examples.json) for `erzia/sportsbook-odds-feed-qa`.

The [OpenAPI input schema](https://api.apify.com/v2/acts/erzia~sportsbook-odds-feed-qa/builds/default/openapi.json) checks the envelope and object array. It leaves nested observation fields unspecified. This fixture does not test offlineQa or the local staging decision. Runtime acceptance is unverified.

Keep using [input.json](input.json) with [the local report](README.md). To compare the reference against a local checkout of the published examples at the linked revision, run from the kit root

```sh
python3 -c 'import json,sys; cases=json.load(open(sys.argv[1]))["cases"]; expected=next(c["actorInput"] for c in cases if c["actor"]=="erzia/sportsbook-odds-feed-qa"); sys.exit(0 if expected==json.load(open("growth-kit/feed-batch/actor-input.json")) else 1)' buyer-tasks/examples.json
```

Exit code 0 means exact JSON equality.
