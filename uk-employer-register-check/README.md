# Attach sponsor-register evidence to a UK jobs feed

Send legal employer names or Companies House numbers as strings. Join the results back to input positions using `matchedNameIndices` where available. Store `registerDate`, `companiesHouseDate` and the source links. Finish pagination against the same register edition before classifying missing rows as unresolved.

Example: a known legal entity matches the register and has a recorded SIC code. Attach the dated evidence. A trading name returns nothing, or a newly licensed entity is missing from an older reference snapshot. Send it to manual review. A register match does not establish sponsorship for a specific vacancy, and no match does not establish ineligibility.

[See Erzia Studio’s UK Visa Sponsors by Industry actor](https://apify.com/erzia/uk-visa-sponsors-by-industry).

Prepared by Erzia Studio with AI assistance. Example data is synthetic.

[Illustrative fixture](example.csv).

[See the verified 23–24 December register comparison](history-example.md). It uses two preserved official editions and reports aggregate changes, not licence decisions.

[Try the offline ATS evidence adapter](ats-handoff/README.md) to join a shortlist by exact company number while keeping missing or incomplete evidence visible.
