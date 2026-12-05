#!/usr/bin/env node

import { readFileSync } from 'node:fs';
import fs from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { compileFunction } from 'node:vm';

// Load code only from the shipped template. The model and generated HTML are data inputs.
const templatePath = new URL('../assets/architecture-explorer.html', import.meta.url);
const template = readFileSync(templatePath, 'utf8');
const schema = template.match(/^ +\/\/ BEGIN ARCHITECTURE SCHEMA\s*\n([\s\S]*?)^ +\/\/ END ARCHITECTURE SCHEMA$/m);
if (!schema) throw new Error('The bundled explorer is missing its architecture schema block.');
const validate = compileFunction(`${schema[1]}\nreturn validate;`, [], { filename: fileURLToPath(templatePath) })();

export function fingerprintEncodedPayload(value) {
  let hash = 2166136261;
  for (const character of String(value)) {
    hash ^= character.charCodeAt(0);
    hash = Math.imul(hash, 16777619);
  }
  return `fnv1a-${(hash >>> 0).toString(16).padStart(8, '0')}`;
}

export function validateArchitectureData(data) {
  return validate(data);
}

export function parseArchitectureJson(source) {
  return JSON.parse(source.replace(/^\uFEFF/, ''));
}

export function decodeArchitectureHtml(html) {
  const match = String(html).match(/<script type="text\/plain" id="architecture-data">([\s\S]*?)<\/script>/i);
  if (!match) throw new Error('The HTML does not contain an architecture-data payload.');
  return parseArchitectureJson(Buffer.from(match[1].trim(), 'base64').toString('utf8'));
}

async function main() {
  const args = process.argv.slice(2);
  const htmlIndex = args.indexOf('--html');
  const jsonIndex = args.indexOf('--json');
  if ((htmlIndex === -1) === (jsonIndex === -1)) throw new Error('Specify exactly one of --html or --json.');
  const sourcePath = args[htmlIndex >= 0 ? htmlIndex + 1 : jsonIndex + 1];
  if (!sourcePath) throw new Error('A source path is required.');
  const source = await fs.readFile(sourcePath, 'utf8');
  const data = htmlIndex >= 0 ? decodeArchitectureHtml(source) : parseArchitectureJson(source);
  const errors = validateArchitectureData(data);
  console.log(JSON.stringify({ valid: errors.length === 0, errors }, null, 2));
  if (errors.length) process.exitCode = 1;
}

if (process.argv[1]?.endsWith('preflight-architecture-explorer.mjs')) main().catch(error => { console.error(error.message); process.exitCode = 2; });
