# render-formats — one spec, three formats (the renderer does the drawing)

> Load this file only when the user asks for `--mermaid` or `--svg`. For default
> ASCII you don't need it — `scripts/render.mjs … --format ascii` handles it.

The discipline emits a compact spec (see `ladder-patterns.md`); `scripts/render.mjs`
renders it. **This is the token-economy core:** the LLM never hand-emits Mermaid or
SVG (which would cost 1–5k output tokens and risk the 32k output cap). One spec →
all three formats, no re-generation when the user wants another format.

## Usage

```bash
node scripts/render.mjs <spec.json|-> --format ascii    # default, zero-dep
node scripts/render.mjs <spec.json|-> --format mermaid   # zero-dep, paste into GitHub/Notion
node scripts/render.mjs <spec.json|-> --format svg --out ladder.svg
echo "$SPEC" | node scripts/render.mjs - --format mermaid
```

## ASCII (default)
Pure-node, deterministic, aligned vertical ladder. Cheapest format (≈2–3× fewer
tokens than HTML, 5–8× fewer than SVG). This is the signature output.

## Mermaid
`flowchart TD` with gates as edge labels, ungated transitions as **dotted** edges
(`-.->|"⚠️ ungated"|`), the flywheel as a back-edge to phase 1, and a built-in
class palette (single source of truth — do not inline colors):

```
classDef core  fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20;
classDef gated fill:#fff3e0,stroke:#e65100,color:#bf360c,stroke-dasharray:4 3;
```
Emit inside a ```` ```mermaid ```` fence so GitHub/Obsidian/Notion render it natively.

## SVG (multi-backend fallback)
`render.mjs --format svg` renders the Mermaid to SVG:
1. **mermaid-cli (`mmdc`)** if installed — local, no network.
2. **kroki.io** fallback (POST the Mermaid, get SVG) if `mmdc` is absent but network
   is available.
3. If both fail → clean error with the install hint (`npm i -g @mermaid-js/mermaid-cli`)
   and a nudge to use `--format mermaid` instead. Never a silent broken file.

(For the ASCII signature as an image, `svgbob` can convert the ASCII output to SVG.)

## Which format when
| Want | Use |
|---|---|
| paste into README / chat / terminal / code comment | **ASCII** (default, cheapest) |
| native render in GitHub / Obsidian / Notion | **Mermaid** |
| an image file (slide, doc, blog) | **SVG** |
