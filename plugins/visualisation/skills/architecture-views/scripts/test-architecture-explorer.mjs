import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';
import { normalizePlaywrightModule } from './verify-architecture-explorer.mjs';

const run = promisify(execFile);
const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const namedPlaywright = { chromium: { launch: () => {} } };
const defaultPlaywright = { default: namedPlaywright };
assert.equal(normalizePlaywrightModule(namedPlaywright), namedPlaywright);
assert.equal(normalizePlaywrightModule(defaultPlaywright), namedPlaywright);
const directory = await fs.mkdtemp(path.join(os.tmpdir(), 'architecture-regression-'));
const template = await fs.readFile(path.join(scriptDirectory, '../assets/architecture-explorer.html'), 'utf8');
const catalog = [
  { id: 'client', name: 'Client application / browser shell', displayName: 'Client', kind: 'Container', evidenceState: 'observed', confidence: 'high', evidence: [] },
  { id: 'api', name: 'API service (HTTP boundary)', displayName: 'API', kind: 'Container', evidenceState: 'observed', confidence: 'high', evidence: [] }
];
const graph = { id: 'graph', label: 'Graph', level: 'Container', perspective: 'Logical', scenario: '', renderer: 'graph', direction: 'RIGHT', nodes: catalog.map(({ id }) => ({ id })), edges: ['calls'] };
const sequence = { id: 'sequence', label: 'Sequence', level: 'Container', perspective: 'Process', scenario: 'Request', renderer: 'sequence', participants: ['client', 'api'], mermaid: 'sequenceDiagram\n participant client as Client (browser)\n participant api as API/service\n client->>api: fetchData(request, ...);\n api->>api: cache.set("request")' };
const timestamped = { ...sequence, mermaid: `${sequence.mermaid}\n Note over client,api: Window 17:03-23:28\n Note right of api: Retry api->>client at 17:03-23:28\n Note left of client: Request received at 17:03-23:28` };
const degraded = { ...sequence, mermaid: `${sequence.mermaid}\n unsupported syntax here` };
const cases = [
  ['export-failure', [graph, sequence], 'export'],
  ['graph-first', [graph, sequence], null],
  ['sequence-first', [sequence, graph], null],
  ['sequence-only', [sequence], null],
  ['artifact-only', [graph, timestamped], null],
  ['timestamped-notes', [timestamped], null],
  ['degraded-sequence', [degraded], 'sequence'],
  ['silent-degraded-sequence', [sequence], 'sequence'],
  ['geometry-defect', [graph], 'geometry'],
  ['dependency-failure', [graph], 'dependency']
];
for (const [name, views, failure] of cases) {
  const data = { meta: { title: name, question: 'Request path', repositoryRoot: 'C:/fixture', artifactId: name }, catalog, relationships: [{ id: 'calls', source: 'client', target: 'api', label: 'Requests data with full evidence', displayLabel: 'Requests data', evidenceState: 'observed', confidence: 'high', evidence: [] }], views };
  // Delay completion beyond the old 250ms sleep to regress premature exports.
  // The defect fixture instead forces two leaves to the same final position so
  // the verifier must fail on exact post-layout geometry.
  const stop = failure === 'geometry'
    ? 'stop: () => { const testLeaves = cy.nodes().filter(node => !node.isParent()); testLeaves[1].position(testLeaves[0].position());'
    : 'stop: async () => { await new Promise(resolve => setTimeout(resolve, 700));';
  let html = template.replace('stop: () => {', stop);
  if (name === 'silent-degraded-sequence') html = html.replace('mermaid.initialize(mermaidConfig());', 'mermaid.initialize(mermaidConfig()); mermaid.render = async () => { throw new Error("Deliberate silent Mermaid failure"); };');
  if (failure === 'export') html = html.replace("if (!state.cy) throw new Error('The graph is not ready.');", "throw new Error('Graph canvas could not write PNG');");
  const htmlPath = path.join(directory, `${name}.html`);
  const json = name === 'graph-first' ? `\uFEFF${JSON.stringify(data)}` : JSON.stringify(data);
  await fs.writeFile(htmlPath, html.replace('__ARCHITECTURE_DATA_BASE64__', Buffer.from(json).toString('base64')));
  let stdout;
  try {
    ({ stdout } = await run(process.execPath, [path.join(scriptDirectory, 'verify-architecture-explorer.mjs'), '--html', htmlPath, '--output-dir', path.join(directory, name), ...(name === 'artifact-only' ? [] : ['--regression-controls']), ...(failure === 'dependency' ? ['--simulate-deps-failure'] : [])], { timeout: 150000 }));
  } catch (error) {
    if (!failure) throw error;
    assert.equal(error.code, failure === 'dependency' ? 2 : 1);
    stdout = error.stdout;
  }
  const summary = JSON.parse(stdout);
  const report = JSON.parse(await fs.readFile(summary.report, 'utf8'));
  assert.equal(summary.automatedChecks, report.automatedChecks);
  assert.equal(summary.errorCounts.sequence, failure === 'sequence' ? 1 : 0);
  assert.deepEqual(summary.failedViews, failure === 'sequence' ? ['sequence'] : ['geometry', 'export'].includes(failure) ? ['graph'] : []);
  assert.equal(summary.errorCounts.exports, ['sequence', 'export'].includes(failure) ? 1 : 0);
  assert.equal(report.status, failure === 'dependency' ? 'verification unavailable' : failure ? 'verification failed' : 'visual inspection pending');
  if (failure !== 'dependency') {
    assert.equal(report.automatedChecks, failure ? 'failed' : 'passed');
    assert.equal(report.geometry.errors > 0, failure === 'geometry');
    if (failure === 'geometry') assert.equal(report.geometry.issues.some(issue => issue.code === 'node-overlap'), true);
    if (views[0].renderer === 'graph') {
      if (name === 'artifact-only') assert.equal(report.controlCandidate, undefined);
      else assert.deepEqual(report.controlCandidate.edgeRouting, [{ direction: 'downward', curve: 'straight' }]);
      assert.deepEqual(report.views[0].edgeRouting, [{ direction: 'rightward', curve: 'straight' }]);
      assert.equal(report.views[0].geometry.routeCoverage, 'exact-straight-segments');
      if (failure !== 'geometry') assert.equal(report.views[0].geometry.metrics.labels, 1);
    }
    if (name === 'silent-degraded-sequence') {
      assert.deepEqual(report.consoleErrors, []);
      assert.deepEqual(report.pageErrors, []);
    }
    assert.deepEqual(report.views.map(view => view.activeView), views.map(view => view.id));
    for (const view of report.views) {
      assert.equal(view.renderRevision, view.completedRevision);
      assert.equal(view.visualInspection, 'pending');
      if (view.sequence) assert.equal(view.sequence.degraded, failure === 'sequence');
      if (failure === 'sequence') {
        assert.equal(view.exportSkipped, true);
        continue;
      }
      if (failure === 'export' && view.activeView === 'graph') {
        assert.match(view.exportError, /Graph canvas could not write PNG/);
        assert.equal(view.png, undefined);
        continue;
      }
      assert.equal((await fs.readFile(view.displayPreview)).readUInt32BE(16), 960);
    }
    if (name === 'timestamped-notes') {
      const source = report.views[0].sequence.source;
      assert.match(source, /Note over p1, p2: Window 17:03-23:28/);
      assert.match(source, /Note right of p2: Retry api-\s+client at 17:03-23:28/);
      assert.match(source, /Note left of p1: Request received at 17:03-23:28/);
      assert.doesNotMatch(source, /\bp[3-9]\b/);
    }
  }
  console.log(`${name}: passed`);
}

const invalidData = { meta: { title: 'invalid', question: 'Request path', repositoryRoot: 'C:/fixture' }, catalog, relationships: [{ id: 'calls', source: 'client', target: 'missing', label: 'Broken', evidenceState: 'observed', confidence: 'high', evidence: [] }], views: [{ ...graph, edges: ['calls', 'calls'], nodes: [{ id: 'client', parent: 'api' }, { id: 'api', parent: 'client' }] }] };
const invalidHtmlPath = path.join(directory, 'schema-invalid.html');
await fs.writeFile(invalidHtmlPath, template.replace('__ARCHITECTURE_DATA_BASE64__', Buffer.from(JSON.stringify(invalidData)).toString('base64')));
let invalidStdout;
try {
  ({ stdout: invalidStdout } = await run(process.execPath, [path.join(scriptDirectory, 'verify-architecture-explorer.mjs'), '--html', invalidHtmlPath, '--output-dir', path.join(directory, 'schema-invalid')], { timeout: 150000 }));
} catch (error) {
  assert.equal(error.code, 1);
  invalidStdout = error.stdout;
}
const invalidReport = JSON.parse(invalidStdout);
assert.equal(invalidReport.status, 'artifact invalid');
assert.equal(invalidReport.failureKind, 'schema');
assert.equal(invalidReport.automatedChecks, 'failed');
assert.ok(invalidReport.errorCounts.preflight > 0);
try {
  await run(process.execPath, [path.join(scriptDirectory, 'verify-architecture-explorer.mjs'), '--html', invalidHtmlPath, '--output-dir', path.join(directory, 'schema-full'), '--full-report']);
  assert.fail('An invalid artifact must fail verification.');
} catch (error) {
  assert.equal(error.code, 1);
  const fullReport = JSON.parse(error.stdout);
  assert.equal(fullReport.status, 'artifact invalid');
  assert.ok(fullReport.preflightErrors.length > 0);
  assert.ok(Array.isArray(fullReport.views));
}
console.log('schema-invalid: passed');
console.log(`Artifacts retained at ${directory}`);
