'use strict';
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const { mkdtempSync, rmSync, writeFileSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { test } = require('node:test');

const cli = (...files) => spawnSync(process.execPath, [join(__dirname, 'compare.cjs'), ...files],
  { cwd: __dirname, encoding: 'utf8' });
const result = (...files) => {
  const r = cli(...files);
  assert.equal(r.status, 0, r.stderr);
  return JSON.parse(r.stdout);
};
const map = [
  { old_url: 'https://shop.example/old-a', expected_url: 'https://shop.example/products/a' },
  { old_url: 'https://shop.example/old-b', expected_url: 'https://shop.example/products/b' },
];
const row = (i, status = 200) => ({ url: map[i].old_url, finalUrl: map[i].expected_url, status });

function withInputs(snapshot, check, approved = map) {
  const dir = mkdtempSync(join(tmpdir(), 'redirect-compare-test-'));
  try {
    const m = join(dir, 'map.json'), s = join(dir, 'snapshot.json');
    writeFileSync(m, JSON.stringify(approved));
    writeFileSync(s, JSON.stringify(snapshot));
    check(m, s);
  } finally { rmSync(dir, { recursive: true, force: true }); }
}

test('one real CLI export separates wrong 200, 410, 429 and correct targets', () => {
  const r = result('map.json', 'after.json');
  assert.equal(r.decision, 'FAIL');
  assert.deepEqual(r.counts, { pass: 2, wrong_target: 1, broken: 1, unverified: 1 });
  assert.deepEqual(r.rows.map(({ verdict, reason }) => [verdict, reason]), [
    ['wrong_target', 'http_200'], ['pass', 'http_200'], ['broken', 'http_410'],
    ['unverified', 'http_429'], ['pass', 'http_200'],
  ]);
});

test('missing URL and duplicates are inconclusive, not clean or broken', () => {
  withInputs([row(0), row(0, 404)], (m, s) => {
    const r = result(m, s);
    assert.equal(r.decision, 'INCONCLUSIVE');
    assert.equal(r.counts.unverified, 2);
    assert.deepEqual(r.rows.map(({ verdict, reason }) => [verdict, reason]),
      [['unverified', 'duplicate_row'], ['unverified', 'missing_row']]);
  });
});

test('scope extras prevent a pass and are not interpreted as map failures', () => {
  withInputs([row(0), row(1), { url: 'https://shop.example/outside', status: 404 }], (m, s) => {
    const r = result(m, s);
    assert.equal(r.decision, 'INCONCLUSIVE');
    assert.equal(r.excluded, 1);
    assert.equal(r.counts.pass, 2);
    assert.equal(r.counts.broken, 0);
  });
});

test('full exact match passes and a valid numeric status string works', () => {
  withInputs([row(0), row(1, '200')], (m, s) => {
    const r = result(m, s);
    assert.equal(r.decision, 'PASS');
    assert.equal(r.counts.pass, 2);
  });
});

test('an errored response with status 404 stays unverified', () => {
  withInputs([{ ...row(0, 404), error: 'timeout' }, row(1)], (m, s) => {
    const r = result(m, s);
    assert.equal(r.decision, 'INCONCLUSIVE');
    assert.equal(r.rows[0].reason, 'request_error');
  });
});

test('invalid map and non-array export exit 2', () => {
  withInputs([row(0)], (m, s) => assert.equal(cli(m, s).status, 2), [map[0], map[0]]);
  withInputs({ items: [row(0)] }, (m, s) => assert.equal(cli(m, s).status, 2));
});

test('two-export mode retains the existing decision, counts and excluded shape', () => {
  const r = result('map.json', 'before.json', 'after.json');
  assert.equal(r.decision, 'FAIL');
  assert.deepEqual(r.counts, { unchanged: 1, new_issue: 2, fixed: 1, still_open: 0, unverified: 1 });
  assert.deepEqual(r.excluded, { before: 0, after: 0 });
  assert.equal(r.rows[0].current, 'wrong_target');
  assert.equal(r.rows[0].change, 'new_issue');
});
