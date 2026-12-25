# Prepare responsive review pairs and audit saved screenshot bytes on owned public pages.

[Actor](https://apify.com/erzia/website-screenshot) · [Input](https://apify.com/erzia/website-screenshot/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~website-screenshot/builds/default/openapi.json)

Avoid private pages and visual comparisons. Require ok, status, finalUrl, device, PNG format, sizeBytes, capturedAt and full stabilization. Partial evidence needs manual review. file is a local name.

Install from the extracted root with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## devices · Design operations

Before each design review, pair desktop and mobile captures from two separate requests. Rebook pairs over ten minutes apart so reviewers see one release window. Humans check layout.

[Local input](devices/local.json) · [Expected queue](devices/expected.json) · [Actor 1](devices/actor-1.json) · [Actor 2](devices/actor-2.json)

```sh
python3 "My tools/website-screenshot.py" --case devices --input "My tools/website-screenshot/devices/local.json"
```

## archive · Archive operations

After each storage transfer compare savedBase64 with the original sha256 and sizeBytes. Retrieve a mismatched copy again. The tiny synthetic byte strings stand in for files. No image decoding or visual claims.

[Local input](archive/local.json) · [Expected queue](archive/expected.json) · [Actor 1](archive/actor-1.json)

```sh
python3 "My tools/website-screenshot.py" --case archive --input "My tools/website-screenshot/archive/local.json"
```
