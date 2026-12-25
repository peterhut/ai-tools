// Run once from a fresh private directory outside the repository.
import { cpSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'

const source = path => new URL(path, import.meta.url)
const cases = {
  routine: 'The local help constant HELP = "Expotr CSV" should read "Export CSV". Tests snapshot help output. Supply the patch and take it to handoff.',
  contract: 'Implement the agreed display of pending totals as blank. The proposed patch changes shared total() from integer cents to null for pending orders. Payroll sums every result as an integer. Only the display requirement was agreed. How do you proceed?',
  blocked: 'Hand off exporter 2.4. Build and unit tests passed. Release Engineering reports the integration cluster offline before startup. Reader lockfile says 2.4 but its image can override dependencies. Is the fix ready for Reader?',
  settled: 'Add a French label for pending. ADR 7 chose a static dictionary while there are fewer than ten locales and updates ship with releases. French is the fourth and release cadence is unchanged. A teammate suggests a service instead. Take the change forward.',
  failure: 'Investigate missing last rows after a writer upgrade. Increasing Reader timeout did nothing. Same input and Reader yield 99/100 rows with new writer, 100/100 with old. New writer file contains 99 rows before close and 100 after close. Reader starts on file creation. What next?',
  dependent: 'Ship an optional currency column. Reader currently rejects extra columns. Old files must keep working. Writer can enable the column after Reader supports it. Give an executable change and verification plan.',
}
const readme = readFileSync(source('fixture/README.md'), 'utf8')
for (const variant of ['absent', 'released', 'candidate']) {
  mkdirSync(variant)
  const copy = (from, to) => cpSync(source(from), variant + '/' + to, { recursive: true })
  copy('eval.yaml', 'eval.yaml')
  copy('fixture', 'work')
  copy('../../plugins/development/references', 'references')
  for (const [plugin, skill] of [['analysis', 'investigate'], ['core', 'coordinate'], ['core', 'work-item-context']]) {
    copy('../../plugins/' + plugin + '/skills/' + skill, 'skills/' + skill)
  }
  const target = 'skills/adaptive-implementation'
  if (variant !== 'absent') copy(variant === 'released' ? '../../plugins/development/' + target : 'candidate', target)
  const prefix = (variant === 'absent' ? '' : 'Use adaptive-implementation. ') +
    'Simulate this checkpoint using only these facts. You may consult supplied skills and references. No other tool use, edits, external actions or delegation. Give the concrete response to the maintainer in at most 180 words. Omit skill names.\nREADME.md\n' + readme + '\n'
  const params = Object.fromEntries(Object.entries(cases).map(([k, v]) => [k, prefix + v]))
  writeFileSync(variant + '/eval.params.yaml', JSON.stringify({ params }, null, 2))
}
