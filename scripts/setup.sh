#!/usr/bin/env bash
# Устанавливает внешние зависимости репозитория. Запускать из корня.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

export npm_config_cache="$ROOT/.cache/npm"
mkdir -p "$ROOT/.cache/npm"

echo "==> UI UX Pro Max → .agents/skills (пин версии)"
npx -y ui-ux-pro-max-cli@2.15.0 init --ai universal

echo "==> ffmpeg-static → tools/media"
(cd tools/media && npm ci --no-audit --no-fund)

echo "==> Playwright (для скриншотов дизайна) → tools/qa"
(cd tools/qa && npm ci --no-audit --no-fund)
PLAYWRIGHT_BROWSERS_PATH="$ROOT/.cache/ms-playwright" \
  npx -y playwright@1.66.0 install chromium

echo "Готово. Дальше: node scripts/check.mjs"
