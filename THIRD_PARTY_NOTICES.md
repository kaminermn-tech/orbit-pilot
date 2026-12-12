# Third-party notices

Часть репозитория содержит материалы сторонних авторов. Их лицензии сохранены
рядом с файлами (`LICENSE` в каталоге скила) и продублированы здесь.

## Вендоренные скилы (распространяются в репозитории)

| Компонент | Источник | Commit | Лицензия | Изменения |
|---|---|---|---|---|
| `napkin` | https://github.com/theYahia/napkin | `1bc804997353a92cf7790d3ebd562e2155ef0828` | MIT, © 2026 theYahia | нет |
| `stop-slop` | https://github.com/hardikpandya/stop-slop | `8da1f030185bdfe8471220585162991eaeb970e9` | MIT, © Hardik Pandya | нет |
| `founder` | https://github.com/bmacbuilds/founder-skill | `d5475416f8a2fbd5066eecb6a9d9c21bbdf1b839` | MIT, © 2026 Brian MacDonald | `${CLAUDE_SKILL_DIR}` → `.` |
| `copywriting` | https://github.com/coreyhaines31/marketingskills | `64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1` | MIT, © 2025 Corey Haines | нет |
| `cro` | то же | то же | MIT, © 2025 Corey Haines | нет |
| `pricing` | то же | то же | MIT, © 2025 Corey Haines | нет |
| `marketing-plan` | то же | то же | MIT, © 2025 Corey Haines | нет |
| `copy-editing` | то же | то же | MIT, © 2025 Corey Haines | нет |

Тексты лицензий: `.dsh/skills/<name>/LICENSE`; источник и commit также указаны
в `.dsh/skills/<name>/VENDOR.md`.

## Не распространяется в репозитории

- **UI UX Pro Max** — устанавливается скриптом `scripts/setup.sh` из npm
  (`ui-ux-pro-max-cli`, MIT) в `.agents/skills`, каталог в `.gitignore`.
- **Шрифты** Unbounded, Onest, JetBrains Mono — SIL Open Font License 1.1,
  подключаются с Google Fonts, файлы шрифтов не включены.
- **ffmpeg-static**, **Playwright**, **python-pptx** — зависимости, ставятся
  локально, в репозиторий не входят.

## Медиа

Лендинг, презентация, видео и озвучка созданы для этого демо. Продукт «Orbit»,
метрики и кейсы вымышлены. Озвучка синтезирована системным голосом macOS
(`say`), музыка и сторонние изображения не использованы.
