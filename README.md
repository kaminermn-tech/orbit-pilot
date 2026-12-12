# Orbit — пилот конвейера DSH

Демонстрационный проект: один продукт — четыре формата. Лендинг, дизайн-система, питч-дек
и видео с озвучкой собираются из одного источника правды и версионируются в GitHub.

## Что внутри

| Путь | Что это |
|---|---|
| `apps/landing/` | Лендинг: HTML + CSS, без сборки |
| `design/DESIGN.md` | Дизайн-контекст для агентов (токены, правила, запреты) |
| `docs/design-system/orbit/` | MASTER.md из UI UX Pro Max |
| `scripts/build-deck.py` | Генератор дека PPTX (python-pptx) |
| `scripts/build-video.mjs` | Сборка ролика: кадры + `say` + `ffmpeg` |
| `artifacts/` | Готовые PPTX, PDF, MP4, SRT и скриншоты |
| `.dsh/skills/` | Наши и вендоренные скилы (с `VENDOR.md` и пином commit) |
| `.agents/skills/` | UI UX Pro Max, установленный CLI |

## Быстрый старт

```bash
# лендинг
open apps/landing/index.html

# дек
python3 scripts/build-deck.py

# видео (нужен tools/media/node_modules/ffmpeg-static)
node scripts/build-video.mjs

# проверки
node scripts/check.mjs
```

## Скилы

- Встроенные DSH: `office`, `office-docx`, `office-pptx`, `office-xlsx`
- Установленные: `ui-ux-pro-max` (+ `design`, `slides`, `ui-styling`, `brand`, `banner-design`)
- Вендоренные: `napkin`, `stop-slop`, `copywriting`, `cro`, `pricing`, `marketing-plan`,
  `copy-editing`, `founder`

Правило: чужой скил попадает в репозиторий только с `VENDOR.md` (источник, commit, лицензия)
и после чтения `SKILL.md`.

## Артефакты пилота

- `artifacts/orbit-pitch.pptx` — редактируемый дек, 6 слайдов 16:9
- `artifacts/orbit-pitch.pdf` — версия для отправки
- `artifacts/orbit-pitch.mp4` — ролик 62 с, 1920×1080, AAC-стерео
- `artifacts/orbit-pitch.srt` — субтитры
- `artifacts/screens/` — лендинг на 1440 / 768 / 375
