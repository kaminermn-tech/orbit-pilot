# ascii-style — the signature look (script-rendered; hand-drawn is the fallback)

ASCII is the signature format: zero-dependency, pastes into any README, chat, code
comment, SSH session, or terminal, and the cheapest by token (≈2–3× under HTML,
5–8× under SVG).

## Preferred path: let the script draw it

`scripts/render.mjs … --format ascii` renders the spec into a **deterministically
aligned** ladder. Prefer this. LLMs are measurably weak at the spatial/positional
precision ASCII needs (ASCIIBench, arXiv 2512.04125); the script removes that
failure mode entirely and costs near-zero tokens (you emit a small spec, not a
hand-aligned grid).

## Fallback path: draw it yourself (no node available)

If you can't run the script, draw the ladder by hand using this grammar, then run
the validation checklist below.

- One column. Phases stack vertically; the `│`/`▼` spine shares one column (8 spaces).
- Header: `PHASE N ─ Name ` then `─`-fill, then a right-aligned `[TAG]`, total ≤ 72 cols.
- Body indented 2 spaces. Gate line: `        ▼  GATE: <condition>`.
- Flywheel: `        └──► 🔄 FLYWHEEL: a → b → c → a`. No loop → write
  `(linear — no flywheel: …)`.

Character set: `│ ▼ └ ┌ ┐ ┼ ├ ┤ ─ ──► 🔄 ⚠️`.

### Mandatory validation (hand-drawn only — cheap, text-based, no PNG)

We deliberately skip the token-expensive "render to PNG and vision-check" loop that
other diagram skills use (it costs ~1.5–2.5k tokens per round). Instead, re-read
your own text output once:

- [ ] Do all `│`/`▼` connectors line up in one column?
- [ ] Does every phase header have a `[TAG]`?
- [ ] Exactly one gate between each pair of phases?
- [ ] Any line > 72 chars? (wrap/shorten)
- [ ] Ungated transitions shown as `⚠️ ungated`, not silently skipped?

If a composite won't stay aligned, switch to `--format mermaid` rather than ship a
broken grid — a misaligned ladder kills the first impression.

## Reference exemplar
`examples/RAIN-FLYWHEEL.md` — the gold-standard ladder this skill emulates.
