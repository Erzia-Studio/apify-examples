'use strict';
const { readFileSync, statSync } = require('node:fs');

const validUrl = (v) => {
  if (typeof v !== 'string' || v.length > 2048 || !/^https?:\/\//i.test(v) ||
      /[\s#\\]/.test(v) || /%(?![0-9a-f]{2})/i.test(v)) return false;
  try {
    const u = new URL(v);
    return !!u.hostname && !u.username && !u.password;
  } catch { return false; }
};

function approvedTargets(map) {
  const expected = new Map();
  for (const r of map) {
    if (!validUrl(r?.old_url) || !validUrl(r?.expected_url) || expected.has(r.old_url))
      throw Error('Invalid or duplicate old URL in approved map.');
    expected.set(r.old_url, r.expected_url);
  }
  return expected;
}

function index(rows, expected) {
  const grouped = new Map(); let extras = 0;
  for (const r of rows) {
    if (!expected.has(r?.url)) { extras++; continue; }
    grouped.set(r.url, grouped.has(r.url) ? null : r);
  }
  return [grouped, extras];
}

function classify(r, want) {
  if (r === undefined) return ['unverified', 'missing_row'];
  if (r === null) return ['unverified', 'duplicate_row'];
  if (r.error) return ['unverified', 'request_error'];
  const status = typeof r.status === 'number' ? r.status :
    typeof r.status === 'string' && /^[1-5]\d{2}$/.test(r.status) ? Number(r.status) : NaN;
  if (!validUrl(r.finalUrl) || !Number.isInteger(status) || status < 100 || status > 599)
    return ['unverified', 'malformed_response'];
  const reason = 'http_' + status;
  if (status === 404 || status === 410) return ['broken', reason];
  if (status < 200 || status >= 300) return ['unverified', reason];
  return [r.finalUrl === want ? 'pass' : 'wrong_target', reason];
}

function compare(map, before, after) {
  if (!Array.isArray(map) || !map.length || map.length > 10000 ||
      ![before, after].every(x => Array.isArray(x) && x.length <= 20000))
    throw Error('Expected 1–10,000 approved URLs and two arrays of at most 20,000 rows.');
  const expected = approvedTargets(map);
  const [prev, extraBefore] = index(before, expected), [now, extraAfter] = index(after, expected);
  const counts = { unchanged: 0, new_issue: 0, fixed: 0, still_open: 0, unverified: 0 };
  let hasIssue = false;
  const rows = [...expected].map(([old_url, expected_url]) => {
    const b = prev.get(old_url), a = now.get(old_url);
    const [previous, previous_reason] = classify(b, expected_url);
    const [current, current_reason] = classify(a, expected_url);
    hasIssue ||= current === 'broken' || current === 'wrong_target';
    const change = [previous, current].includes('unverified') ? 'unverified' :
      previous === 'pass' ? current === 'pass' ? 'unchanged' : 'new_issue' :
      current === 'pass' ? 'fixed' : 'still_open';
    counts[change]++;
    return {
      old_url, expected_url, previous, previous_reason, current, current_reason, change,
      previous_final_url: validUrl(b?.finalUrl) ? b.finalUrl : null,
      current_final_url: validUrl(a?.finalUrl) ? a.finalUrl : null,
    };
  });
  const decision = hasIssue ? 'FAIL' : counts.unverified || extraBefore || extraAfter ? 'INCONCLUSIVE' : 'PASS';
  return { decision, counts, excluded: { before: extraBefore, after: extraAfter }, rows };
}

function compareSingle(map, snapshot) {
  if (!Array.isArray(map) || !map.length || map.length > 10000 ||
      !Array.isArray(snapshot) || snapshot.length > 20000)
    throw Error('Expected 1–10,000 approved URLs and one array of at most 20,000 rows.');
  const expected = approvedTargets(map);
  const [current, extras] = index(snapshot, expected);
  const counts = { pass: 0, wrong_target: 0, broken: 0, unverified: 0 };
  const rows = [...expected].map(([old_url, expected_url]) => {
    const observation = current.get(old_url);
    const [verdict, reason] = classify(observation, expected_url);
    counts[verdict]++;
    return {
      old_url, expected_url, verdict, reason,
      final_url: validUrl(observation?.finalUrl) ? observation.finalUrl : null,
    };
  });
  const decision = counts.wrong_target || counts.broken ? 'FAIL' :
    counts.unverified || extras ? 'INCONCLUSIVE' : 'PASS';
  return { decision, counts, excluded: extras, rows };
}

function read(path) {
  const st = statSync(path);
  if (!st.isFile() || st.size > 16 * 1024 * 1024) throw Error('Expected a regular JSON file up to 16 MiB.');
  return JSON.parse(readFileSync(path, 'utf8').replace(/^\uFEFF/u, ''));
}

if (require.main === module) {
  try {
    const f = process.argv.slice(2);
    if (f.length !== 2 && f.length !== 3)
      throw Error('Usage: node compare.cjs map.json [before.json] after.json');
    const compareExport = f.length === 2 ? compareSingle : compare;
    process.stdout.write(JSON.stringify(compareExport(...f.map(read)), null, 2) + '\n');
  } catch (e) {
    process.stderr.write(e.message + '\n');
    process.exitCode = 2;
  }
}
module.exports = { compare, compareSingle };
