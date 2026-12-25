# Assign employer rechecks to shortlist owners

Who should revisit an employer file today? Match each assigned name exactly after case and whitespace normalization. A missing record on either date, multiple rows or a changed location, route or rating sends the case back to its owner. Pond and Leaf need follow-up. Kite stays off the list. Verify identities manually. No decision about licences, sanctions or vacancies follows from this list.

Prepare two dated local extracts from separately verified complete editions. Retain original files, source URLs and checksums separately. The complete flags are your attestations. This tool cannot verify provenance. The Actor supports current lookup only. The registerDate input can restrict a lookup to the current published edition’s date; it cannot retrieve older files.

From this directory run Python 3.10+ with no dependencies.

```sh
python3 review.py input.json
```

Compare stdout with expected.json. The demo runs offline on synthetic records. Invalid batches exit with HOLD. Use only authorized records. Inspect actor-input.json separately as a request example for [uk-visa-sponsors-by-industry](https://apify.com/erzia/uk-visa-sponsors-by-industry). No Actor execution is required. Review access and charges before any live use.
