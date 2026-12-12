import { chromium } from 'playwright-core'
import { mkdirSync } from 'node:fs'
import { resolve } from 'node:path'

const exe = process.env.CHROME_PATH
const url = 'file://' + resolve('apps/landing/index.html')
const out = resolve('artifacts/screens')
mkdirSync(out, { recursive: true })

const shots = [
  { name: 'desktop-1440', width: 1440, height: 960 },
  { name: 'tablet-768', width: 768, height: 1024 },
  { name: 'mobile-375', width: 375, height: 812 },
]

const browser = await chromium.launch({ executablePath: exe })
for (const s of shots) {
  const page = await browser.newPage({
    viewport: { width: s.width, height: s.height },
    deviceScaleFactor: 1,
  })
  const errors = []
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()))
  page.on('pageerror', (e) => errors.push(String(e)))
  await page.goto(url, { waitUntil: 'load' })
  await page.evaluate(() => document.fonts.ready)
  await page.waitForTimeout(600)
  const m = await page.evaluate(() => ({
    scrollW: document.documentElement.scrollWidth,
    innerW: window.innerWidth,
    h1: getComputedStyle(document.querySelector('h1')).fontFamily,
    body: getComputedStyle(document.body).fontFamily,
  }))
  await page.screenshot({ path: `${out}/${s.name}.png`, fullPage: true })
  console.log(s.name, JSON.stringify(m), errors.length ? `ERRORS ${errors.join(' | ')}` : 'no-console-errors')
  await page.close()
}
await browser.close()
