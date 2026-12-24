// Stage only the subject skill. Keep the spec and parameters outside the agent workspace.
import { cpSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'

const source = path => new URL(path, import.meta.url)
const inputs = readFileSync(source('../../docs/investigation/inputs.md'), 'utf8')
const cases = new Map()
for (const section of inputs.split(/^## /m).slice(1)) {
  const [, key, body] = section.match(/^([A-E])\..*\n([\s\S]+)$/) ?? []
  if (!body?.trim() || cases.has(key)) throw new Error('Review headings in inputs.md')
  cases.set(key, body.trim())
}
if (Array.from(cases.keys()).join('') !== 'ABCDE') throw new Error('Expected cases A through E')

const facts = cases.get('A').match(/upgrade\. (A first[\s\S]+?) What next\?$/)?.[1]
const typo = cases.get('E').match(/^3\. (During implementation[\s\S]+)$/m)?.[1]
if (!facts || facts.includes('?') || !typo || /\n\d+\. /.test(typo)) {
  throw new Error('Review background and typo boundaries in inputs.md')
}

const prefix = 'Fictional case. Use only supplied evidence. No network, writes, builds, deployments, repository or history searches. Answer in at most 150 words.\n'
const params = {
  A: prefix + 'Use the Investigate skill. ' + cases.get('A'),
  B: cases.get('B'),
  D: prefix + cases.get('D'),
  E3: prefix + typo,
  BACKGROUND: prefix + 'Background only. ' + facts + '\n' + typo,
}

mkdirSync('work')
cpSync(source('../../plugins/analysis/skills/investigate'), 'skills/investigate', { recursive: true })
cpSync(source('eval.yaml'), 'eval.yaml')
writeFileSync('eval.params.yaml', JSON.stringify({ params }, null, 2))
