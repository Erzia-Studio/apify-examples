'use strict';
const { readFileSync, statSync } = require('node:fs');
function annotate(jobs, evidence) {
  if (!Array.isArray(jobs) || jobs.length > 5000 ||
      !evidence || !Array.isArray(evidence.rows) || evidence.rows.length > 10000 ||
      !/^\d{4}-\d\d-\d\d$/.test(evidence.registerDate || '') ||
      typeof evidence.complete !== 'boolean') throw new Error('Provide one dated UKVI export and up to 5,000 jobs.');
  const number = v => typeof v === 'string' && /^[A-Z0-9]{8}$/i.test(v.trim()) ? v.trim().toUpperCase() : null;
  const index = new Map();
  for (const x of evidence.rows) {
    if (!x || x.registerDate !== evidence.registerDate) throw new Error('Mixed or absent register dates.');
    const n = number(x.companyNumber);
    if (!n) continue;
    const rows = index.get(n) || [];
    rows.push(x); index.set(n, rows);
  }
  return jobs.map(x => {
    if (!x || typeof x.vacancy_ref !== 'string' || !/^[a-z0-9_-]{1,100}$/i.test(x.vacancy_ref)) throw new Error('Provide an opaque vacancy_ref, not personal data.');
    const n = number(x.company_number), rows = index.get(n) || [];
    const status = !n ? 'missing_or_invalid_company_number' :
      rows.length > 1 ? 'ambiguous_evidence' :
      rows.length === 1 ? 'present_in_dated_register_export' :
      evidence.complete ? 'unresolved_in_export' : 'coverage_unknown';
    return { vacancy_ref:x.vacancy_ref,company_number:n,register_date:evidence.registerDate,status };
  });
}
if (require.main === module) {
  try {
    const path = process.argv[2];
    if (!path || process.argv.length !== 3) throw new Error('Usage: node annotate.cjs input.json');
    const f = statSync(path);
    if (!f.isFile() || f.size > 16 * 1024 * 1024) throw new Error('Expected a regular JSON file up to 16 MiB.');
    const x = JSON.parse(readFileSync(path, 'utf8').replace(/^\uFEFF/u, ''));
    process.stdout.write(JSON.stringify(annotate(x.vacancies, x.evidence), null, 2) + '\n');
  } catch (e) { process.stderr.write(e.message + '\n'); process.exitCode = 2; }
}
module.exports = { annotate };
