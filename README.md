# Orbit — пилот конвейера DSH

> Демонстрационный проект. Продукт «Orbit», метрики, кейсы и адрес `hello@example.com`
> вымышлены; репозиторий показывает конвейер «лендинг → дизайн → дек → видео».
> Всё содержимое двуязычное: русский и английский.

**Живой лендинг:** [kaminermn-tech.github.io/orbit-pilot](https://kaminermn-tech.github.io/orbit-pilot/) ·
[English version](https://kaminermn-tech.github.io/orbit-pilot/en/)

## Что внутри

| Путь | Что это |
|---|---|
| `apps/landing/` | Лендинг RU: HTML + CSS, без сборки |
| `apps/landing/en/` | Лендинг EN, общий `styles.css` |
| `design/DESIGN.md` | Дизайн-контекст для агентов (токены, правила, запреты) |
| `docs/design-system/orbit/` | MASTER.md из UI UX Pro Max |
| `scripts/build-deck.py` | Генератор дека PPTX на двух языках (python-pptx) |
| `scripts/build-video.mjs` | Сборка ролика: кадры + `say` + `ffmpeg` |
| `artifacts/` | Готовые PPTX, PDF, MP4, SRT и скриншоты |
| `.dsh/skills/` | Наши и вендоренные скилы (с `VENDOR.md` и пином commit) |
| `.agents/skills/` | UI UX Pro Max, устанавливается `scripts/setup.sh` |

## Быстрый старт

```bash
# лендинг
open apps/landing/index.html          # RU
open apps/landing/en/index.html       # EN

# деки (оба языка)
python3 scripts/build-deck.py

# видео RU
node scripts/build-video.mjs

# видео EN
SCENES=media/scenes.en.json WORK=media/scenes-en AUDIO=media/audio-en \
OUT=artifacts/orbit-pitch-en.mp4 SRT=artifacts/orbit-pitch-en.srt \
VOICE=Samantha RATE=175 node scripts/build-video.mjs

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

| Файл | Что это |
|---|---|
| `artifacts/orbit-pitch.pptx` / `-en.pptx` | Редактируемый дек, 6 слайдов 16:9 |
| `artifacts/orbit-pitch.pdf` / `-en.pdf` | Версии для отправки |
| `artifacts/orbit-pitch.mp4` / `-en.mp4` | Ролик ~60 с, 1920×1080, AAC-стерео |
| `artifacts/orbit-pitch.srt` / `-en.srt` | Субтитры |
| `artifacts/screens/ru-*.png`, `en-*.png` | Лендинг на 1440 / 768 / 375 |

## Лицензии

- Код и контент этого демо — [MIT](LICENSE).
- Вендоренные скилы — MIT их авторов: тексты в `.dsh/skills/*/LICENSE`,
  сводка в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- UI UX Pro Max и шрифты в репозиторий не входят (устанавливаются/подключаются отдельно).
