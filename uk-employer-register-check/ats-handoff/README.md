# Add dated sponsor-register evidence to an ATS shortlist

An applicant tracking system (ATS) export has five job references. Two share an employer, one refers to a company with conflicting evidence, and the export is incomplete. Add one evidence row per vacancy without treating a missing record as proof that the employer cannot sponsor.

## Try without calling the Actor

Requires Node.js 18+. From this directory:

```sh
node annotate.cjs input.json
```

The [synthetic input](input.json) produces two dated register-presence rows for the repeated employer, one ambiguous row, one coverage-unknown row and one row whose company number needs review. The sample identifiers are fictional. Leading zeros remain strings.

## Adapt it to your team's exports

1. Export only stable vacancy references and employer company numbers from your own ATS. Leave out candidate names, applications, contacts and notes. Do not upload private exports to a public repo.
2. Open the [prefilled Companies House example](https://apify.com/erzia/uk-visa-sponsors-by-industry/examples/check-uk-visa-sponsorship-by-companies-house-number). Replace both sample numbers with your authorized employer numbers as text and keep leading zeros. Check the result limit against your shortlist and review the spending limit before running. Opening the example does not start a run. Keep the same edition across pagination. The Home Office register does not contain company numbers; Companies House identity and the name-based join to licence evidence are different steps.
3. Assemble `evidence` from one edition: `registerDate`, `rows` with `companyNumber` and the same `registerDate`, and `complete`. Set `complete` only after verifying pagination and coverage; it is an adapter flag, not an Actor field.
4. Join by exact company number. Review ambiguous and unresolved rows. This adapter models common eight-character ID shapes, not all entity identifiers; malformed or unsupported values require review. The output describes the dated export only. It does not establish the employer’s legal status today, candidate eligibility or sponsorship for a particular job.

Prepared by Erzia Studio with AI assistance. The adapter and example are offline and do not update the ATS or launch Apify.
