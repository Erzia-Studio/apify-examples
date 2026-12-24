import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const isObject = (value) => value !== null && typeof value === 'object' && !Array.isArray(value);
const is2xx = (value) => Number.isInteger(value) && value >= 200 && value < 300;
const countBy = (rows, key) => {
  const counts = new Map();
  for (const row of rows) if (isObject(row) && typeof row[key] === 'string') counts.set(row[key], (counts.get(row[key]) ?? 0) + 1);
  return counts;
};

export function classify(input) {
  if (!isObject(input) || !Array.isArray(input.approvedMap) || !Array.isArray(input.urlStatusRows) || !Array.isArray(input.screenshotRows)) {
    throw new TypeError('Expected approvedMap, urlStatusRows, and screenshotRows arrays');
  }
  const approved = input.approvedMap;
  const oldCounts = countBy(approved, 'oldUrl');
  const expectedCounts = countBy(approved, 'expectedUrl');
  const statusCounts = countBy(input.urlStatusRows, 'url');
  const captureCounts = countBy(input.screenshotRows, 'url');
  const captureCandidates = [];
  const captureEvidence = [];
  const manualReviewQueue = [];
  const exceptions = [];
  const unconfirmed = [];
  const expectedDestinations = new Set();

  for (const pair of approved) {
    if (!isObject(pair) || typeof pair.oldUrl !== 'string' || typeof pair.expectedUrl !== 'string' || !pair.oldUrl || !pair.expectedUrl) {
      unconfirmed.push({ oldUrl: pair?.oldUrl ?? null, reason: 'invalid_approved_pair' });
      continue;
    }
    const { oldUrl, expectedUrl } = pair;
    expectedDestinations.add(expectedUrl);
    if (oldCounts.get(oldUrl) !== 1 || expectedCounts.get(expectedUrl) !== 1) {
      unconfirmed.push({ oldUrl, expectedUrl, reason: 'duplicate_approved_mapping' });
      continue;
    }
    const matches = input.urlStatusRows.filter((row) => isObject(row) && row.url === oldUrl);
    if (matches.length !== 1) {
      unconfirmed.push({ oldUrl, expectedUrl, reason: matches.length ? 'duplicate_status_rows' : 'missing_status_row', count: matches.length });
      continue;
    }
    const status = matches[0];
    if (!is2xx(status.status) || status.ok !== true || status.error != null) {
      exceptions.push({ oldUrl, expectedUrl, finalUrl: status.finalUrl ?? null, status: status.status ?? null, reason: 'non_2xx_or_status_error' });
      continue;
    }
    if (status.finalUrl !== expectedUrl) {
      exceptions.push({ oldUrl, expectedUrl, finalUrl: status.finalUrl ?? null, status: status.status, reason: 'wrong_final_destination' });
      continue;
    }
    captureCandidates.push({ oldUrl, expectedUrl });
    const captures = input.screenshotRows.filter((row) => isObject(row) && row.url === expectedUrl);
    if (captures.length !== 1) {
      unconfirmed.push({ oldUrl, expectedUrl, reason: captures.length ? 'duplicate_capture_rows' : 'missing_capture_row', count: captures.length });
      continue;
    }
    const capture = captures[0];
    const evidenceKnown = capture.ok === true && is2xx(capture.status) && capture.finalUrl === expectedUrl &&
      typeof capture.fileUrl === 'string' && capture.fileUrl.length > 0 &&
      typeof capture.capturedAt === 'string' && Number.isFinite(Date.parse(capture.capturedAt)) &&
      typeof capture.sha256 === 'string' && /^[a-f0-9]{64}$/.test(capture.sha256);
    if (!evidenceKnown) {
      unconfirmed.push({ oldUrl, expectedUrl, reason: 'capture_evidence_missing_or_invalid' });
      continue;
    }
    if (capture.stabilization === 'partial' || (Array.isArray(capture.stabilizationNotes) && capture.stabilizationNotes.length > 0)) {
      manualReviewQueue.push({ oldUrl, expectedUrl, fileUrl: capture.fileUrl, capturedAt: capture.capturedAt, reason: 'stabilization_not_fully_confirmed' });
      continue;
    }
    if (capture.stabilization !== 'full' || !Array.isArray(capture.stabilizationNotes) || capture.stabilizationNotes.length !== 0) {
      unconfirmed.push({ oldUrl, expectedUrl, reason: 'unknown_stabilization_state' });
      continue;
    }
    captureEvidence.push({ oldUrl, expectedUrl, fileUrl: capture.fileUrl, capturedAt: capture.capturedAt, sha256: capture.sha256 });
  }

  for (const row of input.urlStatusRows) {
    if (!isObject(row) || typeof row.url !== 'string' || !oldCounts.has(row.url)) unconfirmed.push({ url: row?.url ?? null, reason: 'unmapped_status_row' });
  }
  for (const row of input.screenshotRows) {
    if (!isObject(row) || typeof row.url !== 'string' || !expectedDestinations.has(row.url)) unconfirmed.push({ url: row?.url ?? null, reason: 'unmapped_capture_row' });
  }

  return { adapterNote: 'Classification only; no URL checks or screenshot captures were performed.', captureCandidates, captureEvidence, manualReviewQueue, exceptions, unconfirmed };
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const path = process.argv[2];
  if (!path) {
    console.error('Usage: node handoff.mjs <input.json>');
    process.exitCode = 2;
  } else {
    try {
      const report = classify(JSON.parse(await readFile(path, 'utf8')));
      process.stdout.write(`${JSON.stringify(report, null, 2)}\n`);
    } catch (error) {
      console.error(error.message);
      process.exitCode = 1;
    }
  }
}
