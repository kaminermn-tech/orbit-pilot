# phase-grammar — the napkin vocabulary

The ladder is a **vertical** progression (top = first, bottom = last). Vertical is
deliberate: a single column is the spatially simplest thing for an LLM to draw
reliably in ASCII, and it reads as a ladder/staircase — progression you climb.

## Tokens

| Token | Meaning |
|---|---|
| `PHASE N ─ Name ──── [TAG]` | a phase header. Name = short imperative. |
| `[CORE · valuable alone]` | phase pays off on its own, even if later phases never unlock |
| `[GATED]` / `[GATED · speculative]` | phase only opens if the prior gate passes |
| `  one-line what-happens` | indented under the header — what the phase does |
| `A ──► B ──► C` | inline horizontal flow *within* a phase |
| `│` / `▼` | vertical connector between phases |
| `▼  GATE: <condition>` | the unlock condition (see `gate-ladder.md`) |
| `🔄 FLYWHEEL: x → y → z → x` | a feedback loop (see `flywheel-patterns.md`) |
| `└──►` / `┌──┼──┐` | branches / fan-out within or between phases |

## Shape rules

- **3–6 phases.** Fewer = not a ladder; more = collapse adjacent phases.
- **Order by dependency**, never by topic. Phase N must be a prerequisite for N+1.
- **Every phase header gets a tag** (`[CORE]` or `[GATED]`). No untagged phases.
- **One gate per transition.** N phases → N−1 gates.
- Width ≤ ~72 columns so it survives README/terminal/chat wrapping.

## Anti-patterns (reject these)

- Phases that are really *topics* ("Marketing", "Engineering") — those are
  swimlanes, not progression. A phase is a *stage you move through*.
- A ladder with no gates — that's just a list with arrows. The gates are the point.
- 9 phases — nobody reads a 9-rung ladder. Collapse.
- Forced flywheel on a linear plan (see `flywheel-patterns.md` → "when NOT to").

## Minimal vs gated vs flywheel

- `--minimal`: headers + `│`/`▼` only. No gates, no loops. Fastest, most robust.
- `--gated` (default): + `▼ GATE:` lines.
- `--flywheel`: + `🔄 FLYWHEEL:` loops + `[CORE]/[GATED]` graceful-degradation tags
  + optional final "how it all works together" composite (the full treatment).
