import { chromium } from 'playwright-core'
import { mkdirSync } from 'node:fs'
import { resolve } from 'node:path'

const exe = process.env.CHROME_PATH
const out = resolve('artifacts/screens')
mkdirSync(out, { recursive: true })

const pages = [
  { file: 'apps/landing/index.html', prefix: 'ru' },
  { file: 'apps/landing/en/index.html', prefix: 'en' },
]
const shots = [
  { name: 'desktop-1440', width: 1440, height: 960 },
  { name: 'tablet-768', width: 768, height: 1024 },
  { name: 'mobile-375', width: 375, height: 812 },
]

const browser = await chromium.launch({ executablePath: exe })
for (const pg of pages) {
  const url = 'file://' + resolve(pg.file)
  for (const s of shots) {
    const page = await browser.newPage({ viewport: { width: s.width, height: s.height }, deviceScaleFactor: 1 })
    const errors = []
    page.on('console', (m) => m.type() === 'error' && errors.push(m.text()))
    page.on('pageerror', (e) => errors.push(String(e)))
    await page.goto(url, { waitUntil: 'load' })
    await page.evaluate(() => document.fonts.ready)
    await page.waitForTimeout(500)
    const m = await page.evaluate(() => ({
      scrollW: document.documentElement.scrollWidth,
      innerW: window.innerWidth,
      h1: getComputedStyle(document.querySelector('h1')).fontFamily,
    }))
    await page.screenshot({ path: `${out}/${pg.prefix}-${s.name}.png`, fullPage: true })
    console.log(`${pg.prefix}-${s.name}`, JSON.stringify(m), errors.length ? `ERRORS ${errors.join(' | ')}` : 'ok')
    await page.close()
  }
}
await browser.close()
