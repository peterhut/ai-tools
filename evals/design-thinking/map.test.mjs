// Exercise the assumption map in Chromium. Pass a generated map to check it as well as the template.
import assert from 'node:assert/strict'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { chromium } from 'playwright'

const template = fileURLToPath(new URL('../../plugins/core/skills/design-thinking/assets/assumption-map.html', import.meta.url))
const DATA = /(<script type="application\/json" id="map-data">)([\s\S]*?)(<\/script>)/
const target = resolve(process.argv[2] || template)
const screenshot = process.argv[3]
const temp = mkdtempSync(join(tmpdir(), 'assumption-map-'))
const browser = await chromium.launch()

const variant = (name, json) => {
  const path = join(temp, `${name}.html`)
  writeFileSync(path, readFileSync(template, 'utf8').replace(DATA, (_, open, old, close) => open + json + close))
  return path
}

async function withPage(path, run, options = {}) {
  const context = await browser.newContext(options)
  const page = await context.newPage()
  const problems = []
  page.on('pageerror', error => problems.push(error.message))
  page.on('request', request => { if (!request.url().startsWith('file:')) problems.push(request.url()) })
  await page.goto(pathToFileURL(path).href)
  await run(page, context)
  assert.deepEqual(problems, [], 'no script errors or network requests')
  await context.close()
}

const summary = page => page.locator('#summary').inputValue()
const block = (value, number) => value.slice(value.indexOf(`\n${number}. `) + 1).split(/\n(?! {3})/)[0]
const scores = async page => [Number(await page.locator('#uncertainty').inputValue()), Number(await page.locator('#impact').inputValue())]

// Drag a chip by a change in score, wherever sharing a position has displayed it.
async function drag(page, chip, [fromUncertainty, fromImpact], [uncertainty, impact]) {
  const board = await page.locator('#board').boundingBox()
  const box = await chip.boundingBox()
  const [x, y] = [box.x + 20, box.y + 20]
  await page.mouse.move(x, y)
  await page.mouse.down()
  await page.mouse.move(x + (uncertainty - fromUncertainty) * 0.088 * board.width, y - (impact - fromImpact) * 0.088 * board.height, { steps: 8 })
  await page.mouse.up()
}

const checks = {
  async 'acceptance: drag, edit, choose and copy'() {
    const data = JSON.parse(readFileSync(target, 'utf8').match(DATA)[2])
    await withPage(target, async (page, context) => {
      await context.grantPermissions(['clipboard-read', 'clipboard-write'])
      assert.equal(await page.locator('#error').isVisible(), false)
      assert.equal(await page.locator('.chip').count(), data.assumptions.length)
      assert.match(await summary(page), /I have not chosen/)
      assert.doesNotMatch(await summary(page), /by me/)

      // A generated map may already place its first assumption at the usual destination.
      const start = await scores(page)
      const end = start[0] === 2 && start[1] === 3 ? [7, 6] : [2, 3]
      await drag(page, page.locator('.chip').first(), start, end)
      await page.getByLabel('Evidence', { exact: true }).fill('Two developers knew within a day\nand postponed the migration')
      await page.getByLabel('Where the evidence comes from').selectOption('reported')
      await page.getByLabel('Test assumption 2').check()
      await page.getByLabel('What will we try?').fill('Try a migration guide on one real upgrade')
      await page.getByLabel('Which result would change the decision?').fill('They still postpone it')
      if (screenshot) await page.screenshot({ path: screenshot, fullPage: true })
      await page.getByRole('button', { name: 'Copy summary' }).click()
      await page.getByText('Copied.').waitFor()

      const copied = await page.evaluate(() => navigator.clipboard.readText())
      assert.equal(copied, await summary(page))
      assert.ok(block(copied, 1).includes(`Uncertainty ${end[0]}/10, impact ${end[1]}/10`))
      assert.match(block(copied, 1), new RegExp(`moved by me from uncertainty ${start[0]}, impact ${start[1]}`))
      assert.match(block(copied, 1), /Evidence \(reported\): Two developers knew within a day \/ and postponed the migration/)
      assert.ok(copied.includes(`I want to test: 2. ${data.assumptions[1].statement}`))
      assert.match(copied, /Try: Try a migration guide on one real upgrade\nResult that would change the decision: They still postpone it/)
    })
  },
  async 'experiments written for other assumptions survive'() {
    await withPage(template, async page => {
      await page.getByLabel('Test assumption 1').check()
      await page.getByLabel('What will we try?').fill('Time one real migration\nwith two teams')
      await page.getByLabel('Which result would change the decision?').fill('It takes under an hour')
      const experiment = / {3}Not chosen, would try: Time one real migration \/ with two teams\n {3}Result that would change the decision: It takes under an hour/
      assert.doesNotMatch(block(await summary(page), 1), /Not chosen/)
      await page.getByLabel('Test assumption 2').check()
      const value = await summary(page)
      assert.match(value, /I want to test: 2\. /)
      assert.match(block(value, 1), experiment)
      assert.doesNotMatch(block(value, 2), /Not chosen/)
      await page.getByRole('button', { name: /^1\. / }).last().click()
      await page.locator('#statement').fill('Developers lack time to migrate')
      assert.equal((await summary(page)).split('[written for the earlier wording, recheck]').length - 1, 1, 'only the untouched evidence is flagged')
    })
  },
  async 'dragging a fanned-out chip on one axis leaves the other alone'() {
    const crowd = { assumptions: Array.from({ length: 4 }, (_, index) => ({ statement: `Belief ${index}`, uncertainty: 0, impact: 8 })) }
    await withPage(variant('fan', JSON.stringify(crowd)), async page => {
      await drag(page, page.locator('.chip').nth(3), [0, 8], [0, 4])
      assert.match(block(await summary(page), 4), /Uncertainty 0\/10, impact 4\/10/)
      await drag(page, page.locator('.chip').nth(2), [0, 8], [5, 8])
      assert.match(block(await summary(page), 3), /Uncertainty 5\/10, impact 8\/10/)
    }, { viewport: { width: 360, height: 740 } })
  },
  async 'an edit made during a pending copy still needs copying'() {
    await withPage(template, async page => {
      await page.evaluate(() => {
        Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => new Promise(done => { window.finishCopy = done }) } })
      })
      const warns = () => page.evaluate(() => !window.dispatchEvent(new Event('beforeunload', { cancelable: true })))
      const copy = page.getByRole('button', { name: 'Copy summary' })
      await page.locator('#evidence').fill('First version')
      await copy.click()
      await page.locator('#evidence').fill('Second version')
      await page.evaluate(() => window.finishCopy())
      await page.getByText('Copy it again').waitFor({ timeout: 3000 })
      assert.equal(await warns(), true)
      await copy.click()
      await page.evaluate(() => window.finishCopy())
      await page.getByText('Copied.').waitFor()
      assert.equal(await warns(), false)
    })
  },
  async 'rewording a claim flags what was written for the old one'() {
    await withPage(template, async page => {
      const stale = '[written for the earlier wording, recheck]'
      const count = async () => (await summary(page)).split(stale).length - 1
      await page.getByLabel('Test assumption 1').check()
      assert.equal(await count(), 0)
      const statement = page.locator('#statement')
      const original = await statement.inputValue()
      await statement.fill('Developers lack time to migrate')
      const value = await summary(page)
      assert.ok(value.includes(`Earlier wording: ${original}`))
      for (const line of [/^Try: .*/m, /^Result that would change.*/m, /^ {3}Evidence.*Named in the request.*/m]) {
        assert.ok(value.match(line)[0].endsWith(stale), String(line))
      }
      assert.equal(await count(), 3)
      await page.getByLabel('What will we try?').fill('Time one real migration')
      assert.equal(await count(), 2, 'a rewritten experiment is no longer flagged')
      await statement.fill(original)
      assert.equal(await count(), 0)
    })
  },
  async 'keyboard, add, remove and shared positions'() {
    await withPage(template, async page => {
      await page.locator('.chip').first().focus()
      for (const key of ['ArrowLeft', 'ArrowDown', 'ArrowDown', 'ArrowDown']) await page.keyboard.press(key)
      assert.match(block(await summary(page), 1), /Uncertainty 7\/10, impact 6\/10/)
      const [first, second] = await Promise.all([0, 1].map(index => page.locator('.chip').nth(index).boundingBox()))
      assert.ok(Math.abs(first.x - second.x) > 20, 'chips at the same position stay reachable')
      for (let step = 0; step < 12; step++) await page.keyboard.press('ArrowRight')
      assert.match(block(await summary(page), 1), /Uncertainty 10\/10/)
      await page.getByRole('button', { name: 'Add assumption' }).click()
      await page.keyboard.type('Migration takes longer than a day')
      assert.match(block(await summary(page), 3), /Migration takes longer than a day[\s\S]*added by me/)
      await page.getByLabel('Test assumption 2').check()
      await page.getByRole('button', { name: 'Remove this assumption' }).click()
      const value = await summary(page)
      assert.match(value, /Removed by me:\n2\. /)
      assert.match(value, /I have not chosen/)
      for (let left = 2; left; left--) await page.getByRole('button', { name: 'Remove this assumption' }).click()
      assert.equal(await page.locator('#editor').isVisible(), false)
      await page.getByRole('button', { name: 'Add assumption' }).click()
      assert.match(await summary(page), /4\. \(no statement yet\)/)
    })
  },
  async 'crowded corners stay on a phone screen'() {
    const crowd = { assumptions: Array.from({ length: 8 }, (_, index) => ({ statement: `Belief ${index}`, uncertainty: index < 4 ? 10 : 0, impact: 10 })) }
    await withPage(variant('crowd', JSON.stringify(crowd)), async page => {
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no sideways scrolling')
      const board = await page.locator('#board').boundingBox()
      const boxes = await Promise.all((await page.locator('.chip').all()).map(chip => chip.boundingBox()))
      for (const box of boxes) assert.ok(box.x >= board.x - 2 && box.x + box.width <= board.x + board.width + 2, 'chips stay on the board')
      assert.equal(new Set(boxes.map(box => Math.round(box.x))).size, 8)
    }, { viewport: { width: 360, height: 740 } })
  },
  async 'supplied text stays text, scores stay in range'() {
    const hostile = { title: 'A & B', assumptions: [{ statement: '<img src=x onerror=alert(1)> </script>', source: 'nonsense', uncertainty: 99 }] }
    await withPage(variant('hostile', JSON.stringify(hostile).replaceAll('<', '\\u003c')), async page => {
      assert.equal(await page.locator('#app img').count(), 0)
      assert.match(await summary(page), /1\. <img src=x onerror=alert\(1\)> <\/script>\n {3}Uncertainty 10\/10, impact 5\/10\n {3}Evidence \(assumed\): none/)
    })
  },
  async 'broken data is reported'() {
    for (const [name, json] of [['syntax', '{ nope'], ['empty', '{"assumptions": []}'], ['blank', '{"assumptions": [{}]}']]) {
      await withPage(variant(name, json), async page => {
        assert.match(await page.getByRole('alert').textContent(), /could not be loaded/)
        assert.equal(await page.locator('#app').isVisible(), false)
      })
    }
  },
  async 'blocked clipboard leaves the text selected'() {
    await withPage(template, async page => {
      await page.evaluate(() => {
        Object.defineProperty(navigator, 'clipboard', { value: undefined })
        document.execCommand = () => false
      })
      await page.getByRole('button', { name: 'Copy summary' }).click()
      await page.getByText('Copying is blocked').waitFor()
      assert.ok(await page.evaluate(() => { const s = document.getElementById('summary'); return s.selectionEnd - s.selectionStart === s.value.length }))
    })
  },
  async 'touch at phone width in dark mode'() {
    await withPage(template, async (page, context) => {
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no sideways scrolling')
      const box = await page.locator('.chip').first().boundingBox()
      const client = await context.newCDPSession(page)
      const touch = (type, x, y) => client.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] })
      await touch('touchStart', box.x + 20, box.y + 20)
      for (const step of [20, 60, 110]) await touch('touchMove', box.x + 20 - step, box.y + 20 + step)
      await touch('touchEnd')
      assert.match(block(await summary(page), 1), /moved by me from uncertainty 8, impact 9/)
      if (screenshot) await page.screenshot({ path: screenshot.replace(/\.png$/, '-phone.png'), fullPage: true })
    }, { viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true, colorScheme: 'dark' })
  },
}

// Each check has its own browser context.
const results = await Promise.allSettled(Object.values(checks).map(check => check()))
await browser.close()
rmSync(temp, { recursive: true })
Object.keys(checks).forEach((name, index) => {
  const { reason } = results[index]
  console.log(`${reason ? 'FAIL' : 'ok'} ${name}`)
  if (reason) console.log(reason)
})
process.exitCode = results.some(result => result.reason) ? 1 : 0
