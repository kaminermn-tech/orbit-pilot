#!/usr/bin/env node
// render.mjs — napkin renderer. "The LLM thinks, the script draws."
//
// The skill (LLM) emits a small structured spec; this script renders it
// deterministically to ASCII, Mermaid, or SVG. That keeps tokens low (the LLM
// never hand-emits Mermaid/SVG), guarantees ASCII alignment (LLMs are weak at
// spatial precision), and yields all three formats from one spec.
//
// Usage:
//   node render.mjs <spec.json|-> [--format ascii|mermaid|svg] [--out FILE]
//   echo "$SPEC" | node render.mjs - --format ascii
//
// Spec (JSON):
//   {
//     "title": "optional",
//     "phases": [ {"id":"p1","name":"MVP","body":"build ──► users","tag":"core"} ],
//     "gates":  [ {"from":"p1","to":"p2","cond":"WAU > N"},
//                 {"from":"p2","to":"p3","cond":null,"ungated":true} ],
//     "flywheel": {"from":"p3","loop":["revenue","team","product","revenue"]}
//   }
//   tag ∈ core | gated | speculative   (default: gated)
//
// SVG needs mermaid-cli (mmdc) OR network access to kroki.io. ASCII & Mermaid
// are pure-node, zero-dependency.

import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync, readFileSync, rmSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const WIDTH = 72;          // max line width — survives README/terminal/chat wrap
const SPINE = 8;           // column of the │/▼ connector spine

function fail(msg, code = 1) {
  process.stderr.write(`napkin render: ${msg}\n`);
  process.exit(code);
}

// ── args ──────────────────────────────────────────────────────────────────
const argv = process.argv.slice(2);
let inArg = null, format = "ascii", outFile = null;
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === "--format" || a === "-f") format = (argv[++i] || "").toLowerCase();
  else if (a === "--out" || a === "-o") outFile = argv[++i];
  else if (!a.startsWith("-") || a === "-") inArg = a;
}
if (!inArg) fail("usage: node render.mjs <spec.json|-> [--format ascii|mermaid|svg] [--out FILE]", 2);
if (!["ascii", "mermaid", "svg"].includes(format)) fail(`unknown format: ${format}`, 2);

// ── read + validate spec ────────────────────────────────────────────────────
let raw;
if (inArg === "-") raw = readFileSync(0, "utf8");
else { if (!existsSync(inArg)) fail(`spec not found: ${inArg}`, 2); raw = readFileSync(inArg, "utf8"); }

let spec;
try { spec = JSON.parse(raw); } catch (e) { fail(`spec is not valid JSON: ${e.message}`, 2); }
if (!spec || !Array.isArray(spec.phases) || spec.phases.length === 0) {
  fail("spec must have a non-empty 'phases' array", 2);
}
if (spec.phases.length > 6) {
  process.stderr.write(`napkin: warning — ${spec.phases.length} phases (>6). Consider collapsing; a ladder nobody reads defeats the purpose.\n`);
}
const gates = Array.isArray(spec.gates) ? spec.gates : [];

const TAGS = {
  core: "[CORE · valuable alone]",
  gated: "[GATED]",
  speculative: "[GATED · speculative]",
};
const tagText = (t) => TAGS[t] || TAGS.gated;

function gateFor(fromId, toId) {
  return gates.find((g) => g.from === fromId && g.to === toId)
      || gates.find((g) => g.from === fromId);
}

// ── ASCII renderer (deterministic, aligned) ─────────────────────────────────
// Returns RAW wrapped lines (no indent). Callers add their own padding so
// indentation is applied exactly once.
function wrap(text, width) {
  const words = String(text).split(/\s+/);
  const lines = [];
  let cur = "";
  for (const w of words) {
    if ((cur + (cur ? " " : "") + w).length > width && cur) { lines.push(cur); cur = w; }
    else cur += (cur ? " " : "") + w;
  }
  if (cur) lines.push(cur);
  return lines;
}

function renderAscii() {
  const out = [];
  if (spec.title) { out.push(spec.title, "═".repeat(Math.min(WIDTH, spec.title.length))); out.push(""); }
  const spine = " ".repeat(SPINE) + "│";

  spec.phases.forEach((p, i) => {
    const n = i + 1;
    const tag = tagText(p.tag);
    const prefix = `PHASE ${n} ─ ${p.name} `;
    let dashes = WIDTH - prefix.length - tag.length - 1;
    if (dashes < 1) dashes = 1;
    out.push(prefix + "─".repeat(dashes) + " " + tag);
    if (p.body) for (const l of wrap(p.body, WIDTH - 2)) out.push("  " + l);

    // gate to next phase
    if (i < spec.phases.length - 1) {
      const next = spec.phases[i + 1];
      const g = gateFor(p.id, next.id);
      out.push(spine);
      if (g && g.ungated) {
        out.push(" ".repeat(SPINE) + "▼  GATE: ⚠️ ungated — building ahead of proof");
        if (g.cond) { const pad = " ".repeat(SPINE + 9); for (const l of wrap(g.cond, WIDTH - SPINE - 9)) out.push(pad + l); }
      } else if (g && g.cond) {
        const head = " ".repeat(SPINE) + "▼  GATE: ";
        const pad = " ".repeat(head.length);
        const lines = wrap(g.cond, WIDTH - head.length);
        out.push(head + lines[0]);
        for (const l of lines.slice(1)) out.push(pad + l);
      } else {
        out.push(" ".repeat(SPINE) + "▼  GATE: ⚠️ ungated — building ahead of proof");
      }
      out.push(spine);
    }
  });

  // flywheel
  if (spec.flywheel && Array.isArray(spec.flywheel.loop) && spec.flywheel.loop.length) {
    const loop = spec.flywheel.loop.join(" → ");
    const head = " ".repeat(SPINE) + "└──► 🔄 FLYWHEEL: ";
    const pad = " ".repeat(head.length);
    const lines = wrap(loop, WIDTH - head.length);
    out.push(head + lines[0]);
    for (const l of lines.slice(1)) out.push(pad + l);
  } else {
    out.push("");
    out.push("(linear — no flywheel: each phase consumes the prior, nothing compounds back)");
  }
  return out.join("\n") + "\n";
}

// ── Mermaid renderer ────────────────────────────────────────────────────────
const mmEsc = (s) => String(s).replace(/"/g, "'");
function renderMermaid() {
  const out = ["flowchart TD"];
  spec.phases.forEach((p, i) => {
    out.push(`  ${p.id}["PHASE ${i + 1} — ${mmEsc(p.name)}"]`);
  });
  spec.phases.forEach((p, i) => {
    if (i >= spec.phases.length - 1) return;
    const next = spec.phases[i + 1];
    const g = gateFor(p.id, next.id);
    if (g && g.ungated) out.push(`  ${p.id} -.->|"⚠️ ungated"| ${next.id}`);
    else out.push(`  ${p.id} -->|"GATE: ${mmEsc(g && g.cond ? g.cond : "⚠️ ungated")}"| ${next.id}`);
  });
  if (spec.flywheel && Array.isArray(spec.flywheel.loop) && spec.flywheel.loop.length) {
    const from = spec.flywheel.from || spec.phases[spec.phases.length - 1].id;
    const to = spec.phases[0].id;
    out.push(`  ${from} -->|"🔄 ${mmEsc(spec.flywheel.loop.join(" → "))}"| ${to}`);
  }
  out.push("  classDef core fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20;");
  out.push("  classDef gated fill:#fff3e0,stroke:#e65100,color:#bf360c,stroke-dasharray:4 3;");
  spec.phases.forEach((p) => {
    out.push(`  class ${p.id} ${p.tag === "core" ? "core" : "gated"};`);
  });
  return out.join("\n") + "\n";
}

// ── SVG renderer (mmdc → kroki) ─────────────────────────────────────────────
async function renderSvg() {
  const mermaid = renderMermaid();
  // 1) try mermaid-cli (mmdc)
  const probe = spawnSync("mmdc", ["--version"], { encoding: "utf8", shell: process.platform === "win32" });
  if (!probe.error && probe.status === 0) {
    const dir = mkdtempSync(join(tmpdir(), "napkin-"));
    const src = join(dir, "d.mmd");
    const dst = outFile || join(dir, "d.svg");
    writeFileSync(src, mermaid, "utf8");
    const res = spawnSync("mmdc", ["-i", src, "-o", dst, "-b", "transparent"],
      { encoding: "utf8", shell: process.platform === "win32" });
    if (!res.error && res.status === 0) {
      const svg = readFileSync(dst, "utf8");
      rmSync(dir, { recursive: true, force: true });
      return svg;
    }
    rmSync(dir, { recursive: true, force: true });
    process.stderr.write("napkin: mmdc failed, trying kroki.io fallback…\n");
  }
  // 2) fallback to kroki.io (needs network)
  try {
    const resp = await fetch("https://kroki.io/mermaid/svg", {
      method: "POST",
      headers: { "Content-Type": "text/plain" },
      body: mermaid,
    });
    if (resp.ok) return await resp.text();
    throw new Error(`kroki HTTP ${resp.status}`);
  } catch (e) {
    fail(`SVG render unavailable (${e.message}). Install mermaid-cli (npm i -g @mermaid-js/mermaid-cli) or allow network for kroki.io. Tip: --format mermaid gives you the source to paste anywhere.`);
  }
}

// ── dispatch ────────────────────────────────────────────────────────────────
function emit(text) {
  if (outFile && format !== "svg") { writeFileSync(outFile, text, "utf8"); process.stdout.write(`napkin: wrote ${outFile}\n`); }
  else process.stdout.write(text);
}

if (format === "ascii") emit(renderAscii());
else if (format === "mermaid") emit(renderMermaid());
else {
  const svg = await renderSvg();
  if (outFile) { writeFileSync(outFile, svg, "utf8"); process.stdout.write(`napkin: wrote ${outFile}\n`); }
  else process.stdout.write(svg);
}
