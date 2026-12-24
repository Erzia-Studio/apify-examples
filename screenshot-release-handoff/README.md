# Archive release screenshots with a review queue

Capture pages you are allowed to check at a fixed viewport. Keep each downloaded file with the export row that records its requested URL, final URL, capture time and stabilization notes. A file hash verifies saved bytes, not whether the page rendered as intended.

## Try one page

Replace `https://example.com` with a page you own or are authorized to check. Use one desktop PNG for the first check and review the Actor's current pricing and your spending limit before running.

```json
{
  "urls": [
    {
      "url": "https://example.com"
    }
  ],
  "device": "desktop",
  "format": "png",
  "fullPage": true,
  "stableCapture": true,
  "timeoutSeconds": 30
}
```

Example: `ok: true` and `stabilization: full` means the saved file is a candidate for your normal visual check. `ok: true` with `stabilization: partial` goes to manual review, even if a PNG exists. `ok: false` goes in the failure log, not the handoff. Download files you need long term instead of relying on temporary storage.

[See Erzia Studio’s Website Screenshot & Web Page to PDF actor](https://apify.com/erzia/website-screenshot).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).

[Use the combined redirect and screenshot example](../migration-release-handoff/README.md) to select approved release destinations and sort existing capture evidence.
