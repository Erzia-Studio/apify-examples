# Hand off the mobile checkout release

Which captures can design review, and which need QA first? Pair the release manifest with saved PNG metadata by requested URL. Use the mobile preset for every row. The local manifest adds the intended destination and file name. Inspect the pay route for incomplete stabilization and help for a detour. Even DESIGN means a human must inspect the file. This script reads metadata only and makes no visual comparison. Reserved example addresses are placeholders.

From this directory run Python 3.10+ with no dependencies.

```sh
python3 review.py input.json
```

Compare stdout with expected.json. The demo runs offline on synthetic records. Invalid batches exit with HOLD. Use only authorized records. Inspect actor-input.json separately as a request example for [website-screenshot](https://apify.com/erzia/website-screenshot). No Actor execution is required. Review access and charges before any live use.

## Use an existing Apify capture run

1. Export the run's default Dataset as **JSON with all fields**, even if the table view does not show `finalUrl`. Start with mobile PNG captures for the pages in your release plan.
2. Create a local manifest using [input.json](input.json) as a model. Set `release` to your release label. In `targets`, map each requested URL to the approved destination **from your release plan**, not the observed redirect. For example, use `"https://release.example/help": "https://release.example/help"` even if the run reached `/start` instead.
3. Put one row per requested URL in `captures`, keeping `url`, `ok`, `device`, `finalUrl` and `stabilization` from the export. Download each successful PNG via `fileUrl` and set `file` to the local filename (for example, `2.png`), not the remote link. Keep failed rows with `file` empty. Keep the Dataset and image links in an authorized workspace; don't publish them with the demo.
4. Run `python3 review.py your-manifest.json` from this directory. A missing or duplicate row gives **HOLD**; a wrong destination goes to **QA**, even when the capture itself succeeded. **DESIGN** still requires a human to inspect the image.
