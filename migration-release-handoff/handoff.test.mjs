import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { classify } from './handoff.mjs';

const fixture = JSON.parse(await readFile(new URL('./synthetic-input.json', import.meta.url), 'utf8'));
const clone = () => structuredClone(fixture);

test('queues only the exact 2xx destination with full capture evidence', () => {
  const report = classify(fixture);
  assert.deepEqual(report.captureEvidence.map((row) => row.oldUrl), ['https://old.example.test/catalog']);
});

test('keeps wrong target and non-2xx URL results as exceptions', () => {
  const report = classify(fixture);
  assert.deepEqual(report.exceptions.map((row) => row.reason), ['wrong_final_destination', 'non_2xx_or_status_error']);
});

test('routes partial stabilization to manual review', () => {
  const report = classify(fixture);
  assert.equal(report.manualReviewQueue.length, 1);
  assert.equal(report.manualReviewQueue[0].expectedUrl, 'https://new.example.test/contact');
});

test('missing status or capture rows cannot pass', () => {
  const input = clone();
  input.urlStatusRows = input.urlStatusRows.filter((row) => row.url !== 'https://old.example.test/catalog');
  const report = classify(input);
  assert.equal(report.captureEvidence.length, 0);
  assert.ok(report.unconfirmed.some((row) => row.reason === 'missing_status_row'));
});

test('duplicate status rows are unconfirmed, not accepted', () => {
  const input = clone();
  input.urlStatusRows.push(structuredClone(input.urlStatusRows[0]));
  const report = classify(input);
  assert.equal(report.captureEvidence.length, 0);
  assert.ok(report.unconfirmed.some((row) => row.reason === 'duplicate_status_rows'));
});

test('duplicate capture rows are unconfirmed, not accepted', () => {
  const input = clone();
  input.screenshotRows.push(structuredClone(input.screenshotRows[0]));
  const report = classify(input);
  assert.equal(report.captureEvidence.length, 0);
  assert.ok(report.unconfirmed.some((row) => row.reason === 'duplicate_capture_rows'));
});

test('unknown capture evidence is unconfirmed', () => {
  const input = clone();
  delete input.screenshotRows[0].sha256;
  const report = classify(input);
  assert.equal(report.captureEvidence.length, 0);
  assert.ok(report.unconfirmed.some((row) => row.reason === 'capture_evidence_missing_or_invalid'));
});

test('selects only exact 2xx destinations that can be captured later', () => {
  const input = clone();
  input.screenshotRows = [];
  const report = classify(input);
  assert.deepEqual(report.captureCandidates.map(x => x.expectedUrl), [
    'https://new.example.test/catalog',
    'https://new.example.test/contact',
  ]);
  assert.equal(report.captureEvidence.length, 0);
});

test('a screenshot from the wrong final page cannot become evidence', () => {
  const input = clone();
  input.screenshotRows[0].finalUrl = 'https://new.example.test/';
  const report = classify(input);
  assert.equal(report.captureEvidence.length, 0);
  assert.ok(report.unconfirmed.some((row) => row.reason === 'capture_evidence_missing_or_invalid'));
});
