#!/usr/bin/env node
// Без зависимостей: проверяет базовую целостность репозитория.
import { readFileSync, readdirSync, existsSync, statSync } from 'node:fs'
import { join, extname } from 'node:path'

const root = process.cwd()
const errors = []
const warns = []

function walk(dir, acc = []) {
  for (const name of readdirSync(dir)) {
    if (['node_modules', '.git', '.cache', '.tmp', '.tools', '.config'].includes(name)) continue
    const p = join(dir, name)
    const s = statSync(p)
    if (s.isDirectory()) walk(p, acc)
    else acc.push(p)
  }
  return acc
}

const files = walk(root)

// 1. HTML: doctype, lang, title, viewport
for (const f of files.filter((f) => extname(f) === '.html')) {
  const html = readFileSync(f, 'utf8')
  const rel = f.slice(root.length + 1)
  if (!/<!doctype html>/i.test(html)) errors.push(`${rel}: нет <!doctype html>`)
  if (!/<html[^>]+lang="/i.test(html)) errors.push(`${rel}: нет lang у <html>`)
  if (!/<title>[^<]+<\/title>/i.test(html)) errors.push(`${rel}: нет <title>`)
  if (!/name="viewport"/i.test(html)) errors.push(`${rel}: нет viewport`)
  if (/TODO|FIXME|Lorem ipsum/i.test(html)) warns.push(`${rel}: остались заглушки`)
}

// 2. SKILL.md: frontmatter с name/description
for (const f of files.filter((f) => f.endsWith('SKILL.md'))) {
  const md = readFileSync(f, 'utf8')
  const rel = f.slice(root.length + 1)
  const m = md.match(/^---\n([\s\S]*?)\n---/)
  if (!m) { errors.push(`${rel}: нет YAML-frontmatter`); continue }
  if (!/^name:\s*\S+/m.test(m[1])) errors.push(`${rel}: нет name`)
  if (!/^description:\s*\S+/m.test(m[1])) errors.push(`${rel}: нет description`)
}

// 3. Обязательные файлы
for (const required of ['AGENTS.md', 'design/DESIGN.md', 'apps/landing/index.html']) {
  if (!existsSync(join(root, required))) errors.push(`нет обязательного файла: ${required}`)
}

// 4. Внешние скилы должны иметь источник
const vendor = join(root, '.dsh/skills')
if (existsSync(vendor)) {
  for (const name of readdirSync(vendor)) {
    const dir = join(vendor, name)
    if (!statSync(dir).isDirectory()) continue
    if (!existsSync(join(dir, 'VENDOR.md'))) warns.push(`.dsh/skills/${name}: нет VENDOR.md с источником`)
  }
}

for (const w of warns) console.warn(`warn: ${w}`)
if (errors.length) {
  for (const e of errors) console.error(`error: ${e}`)
  process.exit(1)
}
console.log(`ok: ${files.length} файлов проверено, предупреждений ${warns.length}`)
