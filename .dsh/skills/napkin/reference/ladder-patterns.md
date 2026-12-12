# ladder-patterns — the spec schema + named shapes

> Load this file only when the input's structure is non-obvious or the user asks
> for a specific shape. For a plain linear/gated ladder you don't need it.

## The spec (what the LLM emits — the renderer draws it)

The discipline's job is to produce this small JSON, not to draw ASCII by hand.
`scripts/render.mjs` turns it into ASCII / Mermaid / SVG deterministically.

```json
{
  "title": "optional one-liner",
  "phases": [
    {"id": "p1", "name": "Scout", "body": "scan ──► verify ──► proof", "tag": "core"},
    {"id": "p2", "name": "Monetize", "body": "token ──► fees ──► treasury", "tag": "gated"}
  ],
  "gates": [
    {"from": "p1", "to": "p2", "cond": "attention is real (followers up + 1 viral proof)"},
    {"from": "p2", "to": "p3", "cond": null, "ungated": true}
  ],
  "flywheel": {"from": "p2", "loop": ["attention", "volume", "fees", "attention"]}
}
```

- `tag` ∈ `core` (valuable alone) · `gated` · `speculative`. Default `gated`.
- A gate with `"cond": null, "ungated": true` renders the ⚠️ warning. **Never invent
  a cond just to avoid the warning** — the warning is the value.
- Omit `flywheel` if the plan is linear; the renderer prints "linear — no flywheel".
- Keep `phases` ≤ 6 (renderer warns above that).

## Named shapes (pick one; only these are supported by the linear renderer)

| Shape | When | How in the spec |
|---|---|---|
| **linear** | each phase consumes the prior, nothing loops | phases + gates, no `flywheel` |
| **gated** *(default)* | linear but each step has an unlock condition | + `cond` on each gate |
| **flywheel** | an output feeds back and compounds | + `flywheel.loop` closing to phase 1 |
| **fan-out** | one phase branches into parallel efforts | put the branch inline in `body` using `┌──► … └──►`, keep the spine linear |
| **parallel-tracks** | two swimlanes advance together (e.g. content ‖ product) | encode each track as a phase `body` line `A ‖ B`; gates apply to the joined milestone |

> The renderer draws a single vertical spine (the spatially reliable case).
> Fan-out / parallel-tracks are expressed *inside* a phase body, not as a second
> column — this keeps ASCII alignment deterministic. For true 2-D graphs, use
> `--format mermaid` and let Mermaid's layout engine handle it.

## Authoring tips
- Order phases by dependency, not topic. Phase N must be a prerequisite of N+1.
- `body` is one short line of inline flow (`A ──► B ──► C`); the renderer wraps it.
- Gate `cond` is a condition, not a date (see `gate-ladder.md`).
