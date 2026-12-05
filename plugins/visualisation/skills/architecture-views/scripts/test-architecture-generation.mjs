import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';
import { decodeArchitectureHtml } from './preflight-architecture-explorer.mjs';

const run = promisify(execFile);
const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'architecture generation '));
const generator = fileURLToPath(new URL('./generate-architecture-explorer.mjs', import.meta.url));
const preflight = fileURLToPath(new URL('./preflight-architecture-explorer.mjs', import.meta.url));
const modelPath = path.join(directory, 'saved model.json');
const item = { id: 'api', name: 'API – 日本語', kind: 'Container', evidenceState: 'observed', confidence: 'high', evidence: [] };
const data = {
  meta: { title: 'Large saved payload', question: 'Does file transport preserve evidence?', repositoryRoot: directory, generatedAt: '2026-12-05T08:30:00.123+01:00' },
  catalog: [{ ...item, description: 'Evidence with "quotes", `backticks`, and $variables. '.repeat(1800) }],
  relationships: [],
  views: [{ id: 'graph', label: 'Focused view', level: 'Container', perspective: 'Logical', scenario: '', renderer: 'graph', nodes: [{ id: 'api' }], edges: [] }]
};
const original = `\uFEFF${JSON.stringify(data)}`;
assert.ok(original.length > 37548);
await fs.writeFile(modelPath, original);
const args = [generator, '--json', modelPath, '--output-dir', path.join(directory, 'output with spaces')];
assert.ok(args.join(' ').length < 1000);
const first = JSON.parse((await run(process.execPath, args)).stdout);
assert.equal(first.verification, 'not run');
assert.deepEqual(decodeArchitectureHtml(await fs.readFile(first.html, 'utf8')), data);
const second = JSON.parse((await run(process.execPath, args)).stdout);
assert.notEqual(first.html, second.html);
assert.deepEqual(first.artifact, second.artifact);
assert.equal(await fs.readFile(modelPath, 'utf8'), original);
const rawPreflight = await run(process.execPath, [preflight, '--json', modelPath]);
assert.equal(JSON.parse(rawPreflight.stdout).valid, true);

// Failure and retry reuse the saved payload; neither requires model re-emission.
const blocked = path.join(directory, 'blocked');
await fs.writeFile(blocked, 'not a directory');
await assert.rejects(run(process.execPath, [generator, '--json', modelPath, '--output-dir', blocked]));
assert.equal(await fs.readFile(modelPath, 'utf8'), original);
assert.deepEqual(JSON.parse((await run(process.execPath, args)).stdout).artifact, first.artifact);
const invalidPath = path.join(directory, 'invalid.json');
await fs.writeFile(invalidPath, JSON.stringify({ ...data, views: [{ ...data.views[0], nodes: [{ id: 'missing' }] }] }));
await assert.rejects(run(process.execPath, [generator, '--json', invalidPath, '--output-dir', directory]), error => /unknown node missing/.test(error.stderr));
await fs.writeFile(invalidPath, JSON.stringify({ ...data, views: [{ ...data.views[0], layout: { routng: 'STRAIGHT' } }] }));
await assert.rejects(run(process.execPath, [generator, '--json', invalidPath, '--output-dir', directory]), error => /layout has unknown field 'routng'/.test(error.stderr));
for (const generatedAt of [{ day: 5 }, 'not a timestamp', '2026-02-30T09:00:00Z']) {
  await fs.writeFile(invalidPath, JSON.stringify({ ...data, meta: { ...data.meta, generatedAt } }));
  await assert.rejects(run(process.execPath, [generator, '--json', invalidPath, '--output-dir', directory]), error => /meta\.generatedAt/.test(error.stderr));
}
assert.equal((await fs.readdir(directory)).filter(name => name.endsWith('.html')).length, 0);

data.meta.title = 'Updated saved payload';
await fs.writeFile(modelPath, JSON.stringify(data));
const changed = JSON.parse((await run(process.execPath, args)).stdout);
assert.notEqual(changed.html, first.html);
assert.notEqual(changed.artifact.fingerprint, first.artifact.fingerprint);
assert.deepEqual(decodeArchitectureHtml(await fs.readFile(changed.html, 'utf8')), data);
console.log(`File-based generation: passed (${original.length} characters, ${args.join(' ').length}-character arguments; artifacts at ${directory})`);
