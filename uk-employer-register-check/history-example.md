# What changed between two UK sponsor-register editions?

If your employer list was checked yesterday, which records need a second look today? Compare two preserved editions of the official UKVI workers register. Do not compare two old links that now deliver the same current file.

## Verified example: 23 to 24 December 2026

This example uses two real source files, not synthetic changes. The earlier official URL redirected to the later edition when checked on 24 December. We recovered the earlier bytes from the [23 December Wayback capture](https://web.archive.org/web/20261223141930id_/https://assets.publishing.service.gov.uk/media/6b2b8d6dced9b24e634cd3d4/SP_-_Worker_and_Temporary_Worker_Web_Register_-_2026-12-23.csv), verified its capture digest, and compared it with the [24 December UKVI attachment](https://assets.publishing.service.gov.uk/media/6b2ce5edcca583e1904cd448/SP_-_Worker_and_Temporary_Worker_Web_Register_-_2026-12-24.csv).

| Measure | Count |
| --- | ---: |
| Data rows in the 23 December file | 142,507 |
| Data rows in the 24 December file | 142,521 |
| Keys listed only in the later file | 82 |
| Keys found only in the earlier file | 66 |
| Keys whose type or rating changed | 1 |
| Ambiguous keys excluded | 1 |

A comparison key is the normalized **organisation name, town/city, county, and route**. Counts are not unique employers. The comparison groups duplicate rows; a renamed organisation can appear as an old key and a new key. These are differences between two published editions, not dates of licence grant or evidence of revocation. No names from the source files are reproduced here.

- Earlier SHA-256: `18fbe7d293e841eddb1320ee8e48d4aad0d506260c7c6d820e17e3937825e488`
- Later SHA-256: `1a5ccbafe23823c62f4c768c9dca294e04f83b0989a359fe3815f159853478b6`

## Apply this check to your workflow

1. Follow the [official register](https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers). Save each edition with its effective URL, recorded publication date and SHA-256 rather than overwriting the last file.
2. Confirm that both dates have complete, individually verified files. A redirect to a different date, an unverified archive copy, a truncated export or a duplicate edition should not become a statement that nothing changed.
3. Use observed changes to pick records for follow-up. Check today's shortlisted employer names with the [UK Visa Sponsors example task](https://apify.com/erzia/uk-visa-sponsors-by-industry/examples/bulk-uk-visa-sponsor-company-check). The Actor is a sponsor-register lookup; this two-file historical comparison was run separately, not by the Actor.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/); source: UK Home Office, Register of licensed sponsors: workers. Prepared by Erzia Studio with AI assistance.
