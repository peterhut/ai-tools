#!/usr/bin/env node

import fs from 'node:fs/promises';
import path from 'node:path';
import { randomUUID } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { fingerprintEncodedPayload, parseArchitectureJson, validateArchitectureData } from './preflight-architecture-explorer.mjs';

async function main() {
  const args = process.argv.slice(2);
  const values = {};
  for (let index = 0; index < args.length; index += 2) {
    if (!['--json', '--output-dir'].includes(args[index]) || !args[index + 1] || args[index + 1].startsWith('--')) {
      throw new Error('Usage: node <skill>/scripts/generate-architecture-explorer.mjs --json <model.json> --output-dir <directory>');
    }
    values[args[index]] = args[index + 1];
  }
  if (!values['--json'] || !values['--output-dir']) throw new Error('--json and --output-dir are required.');

  // Read the saved payload, including UTF-8 files written by Windows tools.
  // A failed build never consumes or rewrites the model.
  const data = parseArchitectureJson(await fs.readFile(values['--json'], 'utf8'));
  const errors = validateArchitectureData(data);
  if (errors.length) throw new Error(`Architecture preflight failed:\n${errors.join('\n')}`);
  const template = await fs.readFile(new URL('../assets/architecture-explorer.html', import.meta.url), 'utf8');
  const placeholder = '__ARCHITECTURE_DATA_BASE64__';
  if (template.split(placeholder).length !== 2) throw new Error('The explorer template must contain exactly one data placeholder.');
  const encoded = Buffer.from(JSON.stringify(data), 'utf8').toString('base64');
  const fingerprint = fingerprintEncodedPayload(encoded);
  const outputDir = path.resolve(values['--output-dir']);
  await fs.mkdir(outputDir, { recursive: true });
  // A fresh file path makes host previews independent of reload/cache behavior.
  const html = path.join(outputDir, `architecture-${fingerprint}-${randomUUID().slice(0, 8)}.html`);
  await fs.writeFile(html, template.replace(placeholder, encoded), { encoding: 'utf8', flag: 'wx' });
  console.log(JSON.stringify({ html, artifact: { id: data.meta.artifactId || fingerprint, fingerprint }, verification: 'not run' }, null, 2));
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch(error => { console.error(error.message); process.exitCode = 1; });
}
