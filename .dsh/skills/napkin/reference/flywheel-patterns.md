# flywheel-patterns — finding the loop that compounds

A **flywheel** is a feedback loop: a later phase's output feeds an earlier phase's
input, and each turn makes the next turn easier. It's what separates a plan that
*compounds* from a plan that just *runs*.

## How to detect one

Ask: **does any output of a later step become an input to an earlier step?**

- attention → token volume → fees → reinvest in scanning → more attention 🔄
- users → content → SEO → more users 🔄
- data → better model → better product → more users → more data 🔄

If yes, you have a flywheel. Draw it as a back-edge with `🔄`:

```
        └──► 🔄 FLYWHEEL: attention → volume → fees → treasury → inference → attention
```

## Common loop shapes (name the one you find)

| Loop | Pattern |
|---|---|
| **Attention flywheel** | content → attention → distribution → more content |
| **Data flywheel** | usage → data → better model → better product → usage |
| **Marketplace flywheel** | supply → demand → supply (two-sided) |
| **Capital flywheel** | revenue → reinvest → capacity → revenue |
| **Community flywheel** | contributors → features → users → contributors |

## When NOT to draw a flywheel (critical)

Not every plan has one. **Forcing a flywheel onto a linear plan is the #1
strategy-deck lie.** If outputs don't feed back, say so:

```
(linear — no flywheel: each phase consumes the prior, nothing compounds back)
```

A linear plan is fine. Mislabeling it as a flywheel is not. Honesty here is part
of the discipline.

## The composite (full `--flywheel` treatment)

For a complete strategy distillation, after the gated ladder, optionally add a
"how it all works together" composite that shows the engine + the loop in one view
(see `examples/RAIN-FLYWHEEL.md` for the reference exemplar). Keep it ≤ 72 cols and
readable — a composite that needs a magnifying glass defeats the purpose.
