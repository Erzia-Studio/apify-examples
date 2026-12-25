# Prepare responsive review pairs and audit saved screenshot bytes on owned public pages.

[Actor](https://apify.com/erzia/website-screenshot) · [Input](https://apify.com/erzia/website-screenshot/input-schema) · [OpenAPI](https://api.apify.com/v2/acts/erzia~website-screenshot/builds/default/openapi.json)

Avoid private pages and visual comparisons. Require ok, status, finalUrl, device, PNG format, sizeBytes, capturedAt and full stabilization. Partial evidence needs manual review. file is a local name.

From the repository, change to `operator-kit/web-and-catalog`. Install here with `python3 install.py "My tools"` once. The commands below run from that same root. Only local.json goes to the CLI. Each actor-N.json is a separate illustrative request, never executed here. Use only synthetic or authorized data and owned public web targets. complete is a local attestation after checking source coverage. Local rows contain the listed fields plus operator metadata. All thresholds are local decisions.

## Adapt saved PNG evidence

Use existing SUCCEEDED runs for owned public pages. Export the default Dataset as **JSON with all fields** so you retain `finalUrl` even if the table hides it. Start with a private copy of the selected local.json. Set `case`, leave `complete: false` and set top-level `url` from the release plan. Both checks require a simple HTTPS path with no query or fragment and the same requested and approved final URL. Investigate detours separately.

Copy `url`, `finalUrl`, `ok`, `status`, `error`, `device`, `format`, `sizeBytes`, `capturedAt` and `stabilization` into each entry in `rows`. Save the original PNG via its authorized `fileUrl`. Add `file` as the local basename, for example `desktop.png`. Keep links and images private. Retain failed rows for investigation. Missing files, errors, non-2xx status or partial stabilization require manual review. Inspect `stabilizationNotes` before retrying.

- **devices** — Pair exactly one desktop and one mobile PNG for the same release, with distinct filenames and timezone-aware capture times. The CLI compares timestamps only.
- **archive** — Use one desktop row. Keep the original lowercase `sha256` from the Dataset. Set top-level `savedBase64` to the standard Base64 encoding of the transferred file bytes without line breaks or a data URL prefix. Never replace the original digest with one calculated from that copy. A byte mismatch triggers review.

Set `complete: true` only with full coverage and full stabilization, then replace the sample path after `--input` below. A clear result still requires human visual inspection.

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
