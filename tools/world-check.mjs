#!/usr/bin/env node
// world-check - checks the code of a project against its world.
//
// The world (world/) is what a coding agent reads before it writes a line:
// business requirements, domain language, invariants, architecture decisions,
// layers, bounded contexts, rules, gates and change requests. The code (src/)
// is a side effect. This tool reports where the side effect drifted from the
// world - for any language, because it reads the world, not the compiler.
//
//   node tools/world-check.mjs steps/03-invariants-event-ticketing
//   node tools/world-check.mjs steps/03-invariants-event-ticketing --no-tests
//   node tools/world-check.mjs --portfolio steps
//
// No dependencies; Node 22+.

import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { execSync } from "node:child_process";
import { basename, dirname, join, relative, resolve, sep } from "node:path";

const CODE_EXT = [".ts", ".mjs", ".js", ".java", ".cs", ".rs", ".py"];

// ---------------------------------------------------------------- reading

const read = (p) => (existsSync(p) ? readFileSync(p, "utf8") : null);
const readJson = (p) => (existsSync(p) ? JSON.parse(readFileSync(p, "utf8")) : null);
const posix = (p) => p.split(sep).join("/");

function walk(dir, out = []) {
  if (!existsSync(dir)) return out;
  for (const name of readdirSync(dir)) {
    if (["node_modules", "target", "bin", "obj", "out", "__pycache__", ".git"].includes(name)) continue;
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else out.push(p);
  }
  return out;
}

/** Remove comments and string literals, so a rule about code does not fire on prose. */
function codeOnly(text, file) {
  let t = text.replace(/\/\*[\s\S]*?\*\//g, " ");
  t = file.endsWith(".py") ? t.replace(/#.*$/gm, " ") : t.replace(/\/\/.*$/gm, " ");
  return t.replace(/"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`/g, '""');
}

/** Identifiers of a piece of code, and the words inside one (camelCase, PascalCase, snake_case). */
const identifiers = (code) => [...new Set(code.match(/[A-Za-z_][A-Za-z0-9_]*/g) ?? [])];
const words = (id) =>
  id.replace(/([a-z0-9])([A-Z])/g, "$1 $2").replace(/([A-Z]+)([A-Z][a-z])/g, "$1 $2").split(/[\s_]+/).map((w) => w.toLowerCase());

const isTest = (rel) => /(^|\/)tests?\//i.test(rel) || /test/i.test(basename(rel));

export function loadWorld(root) {
  root = resolve(root);
  const w = join(root, "world");
  const project = readJson(join(w, "project.json")) ?? { name: basename(root) };
  const files = walk(root)
    .filter((f) => CODE_EXT.includes(f.slice(f.lastIndexOf("."))))
    .map((f) => ({ abs: f, rel: posix(relative(root, f)) }))
    .filter((f) => !f.rel.startsWith("world/") && !f.rel.startsWith("tools/"));
  for (const f of files) f.text = readFileSync(f.abs, "utf8");
  const md = walk(w).filter((f) => f.endsWith(".md"));
  return {
    root,
    project,
    files,
    src: files.filter((f) => !isTest(f.rel)),
    tests: files.filter((f) => isTest(f.rel)),
    requirements: ids(read(join(w, "business", "requirements.md")), "REQ"),
    glossary: glossary(read(join(w, "domain", "glossary.md"))),
    invariants: ids(read(join(w, "domain", "invariants.md")), "INV"),
    decisions: walk(join(w, "architecture", "decisions")).filter((f) => f.endsWith(".md")),
    layers: readJson(join(w, "architecture", "layers.json")),
    contexts: readJson(join(w, "architecture", "contexts.json")),
    agents: existsSync(join(w, "AGENTS.md")),
    rules: walk(join(w, "rules")).filter((f) => f.endsWith(".md")),
    skills: walk(join(w, "skills")).filter((f) => f.endsWith(".md")),
    gates: readJson(join(w, "gates.json")),
    changes: walk(join(w, "changes")).filter((f) => f.endsWith(".md")).map(change),
    checks: md.flatMap((f) => checkBlocks(f, root)),
  };
}

function ids(text, prefix) {
  if (!text) return null;
  const re = new RegExp(`^#+\\s*(${prefix}-\\d+)\\s*[:\\-]?\\s*(.*)$`, "gm");
  return [...text.matchAll(re)].map((m) => ({ id: m[1], title: m[2].trim() }));
}

function glossary(text) {
  if (!text) return null;
  // one or more markdown tables, e.g. one per bounded context
  const terms = [];
  let head = null;
  for (const line of text.split("\n")) {
    if (!line.trim().startsWith("|")) { head = null; continue; }
    const cells = line.split("|").map((c) => c.trim());
    if (!head) { head = cells.map((c) => c.toLowerCase()); continue; }
    if (cells.every((c) => /^-*$/.test(c))) continue;
    const col = (name) => cells[head.indexOf(name)] ?? "";
    const avoid = col("avoid").replace(/`/g, "").split(",").map((s) => s.trim()).filter(Boolean);
    terms.push({ term: col("term").replace(/\*/g, ""), code: col("in code").replace(/`/g, ""), avoid });
  }
  return terms;
}

function change(file) {
  const text = readFileSync(file, "utf8");
  const field = (name) => (text.match(new RegExp(`^${name}:\\s*(.+)$`, "mi")) ?? [])[1]?.trim();
  return {
    file,
    id: (text.match(/^#\s*(CR-\d+)/m) ?? [])[1] ?? basename(file, ".md"),
    status: (field("Status") ?? "open").toLowerCase(),
    affects: (field("Affects") ?? "").split(",").map((s) => s.trim()).filter(Boolean),
  };
}

/** ```check blocks: machine-readable parts of an ADR or a rule. */
function checkBlocks(file, root) {
  const text = readFileSync(file, "utf8");
  return [...text.matchAll(/```check\s*\n([\s\S]*?)```/g)].map((m) => ({
    ...JSON.parse(m[1]),
    source: posix(relative(root, file)),
  }));
}

// ---------------------------------------------------------------- references between files

/** Paths (relative to root) that a source file refers to, per language. */
function references(world, f) {
  const text = codeOnly(f.text.replace(/(["'])(\.{1,2}\/[^"']+)\1/g, "IMPORT<$2>"), f.rel);
  const segsOf = (dotted, sepChar) => dotted.split(sepChar).filter(Boolean);
  const out = [];
  const src = world.project.source ?? "src";
  const push = (segs) => {
    const p = resolveSegments(world.root, [src, ...segs]);
    if (p) out.push(p);
  };
  if (/\.(ts|mjs|js)$/.test(f.rel)) {
    for (const m of text.matchAll(/IMPORT<([^>]+)>/g)) {
      out.push(posix(relative(world.root, resolve(dirname(f.abs), m[1]))));
    }
  } else if (f.rel.endsWith(".java")) {
    for (const m of text.matchAll(/^\s*import\s+(?:static\s+)?([\w.]+)\s*;/gm)) push(segsOf(m[1], "."));
  } else if (f.rel.endsWith(".cs")) {
    for (const m of text.matchAll(/^\s*using\s+([\w.]+)\s*;/gm)) push(segsOf(m[1], "."));
  } else if (f.rel.endsWith(".rs")) {
    for (const m of text.matchAll(/crate::([\w:]+)/g)) push(segsOf(m[1], ":"));
  } else if (f.rel.endsWith(".py")) {
    for (const m of text.matchAll(/^\s*(?:from|import)\s+([\w.]+)/gm)) push(segsOf(m[1], "."));
  }
  return out;
}

function resolveSegments(root, segs) {
  for (let n = segs.length; n > 1; n--) {
    const p = join(root, ...segs.slice(0, n));
    if (existsSync(p) || CODE_EXT.some((e) => existsSync(p + e))) return posix(relative(root, p));
    // a folder is named in lower case on disk but in PascalCase in a C# namespace
    const lower = join(root, ...segs.slice(0, n).map((s, i) => (i === 0 ? s : s.toLowerCase())));
    if (existsSync(lower)) return posix(relative(root, lower));
  }
  return null;
}

const under = (path, folder) => path === folder || path.startsWith(folder.replace(/\/$/, "") + "/");

// ---------------------------------------------------------------- checks

export function check(world, { tests = true } = {}) {
  const results = [];
  const add = (name, ok, detail, problems = []) => results.push({ name, ok, detail, problems });

  if (world.requirements) {
    const missing = world.requirements.filter((r) => !world.tests.some((t) => t.text.includes(r.id)));
    add("requirements", !missing.length,
      `${world.requirements.length} requirements, each needs a test that names it`,
      missing.map((r) => `${r.id} (${r.title}) has no test`));
  }

  if (world.glossary) {
    const problems = [];
    for (const g of world.glossary) {
      for (const word of g.avoid) {
        const target = word.toLowerCase();
        for (const f of world.src) {
          const hit = identifiers(codeOnly(f.text, f.rel)).find((id) => words(id).some((x) => x === target || x === target + "s"));
          if (hit) problems.push(`${f.rel} says "${hit}" - the domain says "${g.term}" (in code: ${g.code})`);
        }
      }
    }
    add("glossary", !problems.length, `${world.glossary.length} terms of the domain language`, problems);
  }

  if (world.invariants) {
    const missing = world.invariants.filter((i) => !world.tests.some((t) => t.text.includes(i.id)));
    add("invariants", !missing.length,
      `${world.invariants.length} invariants, each needs a test that names it`,
      missing.map((i) => `${i.id} (${i.title}) is not protected by a test`));
  }

  if (world.checks.length) {
    const problems = [];
    for (const c of world.checks) {
      if (!c.forbid) continue;
      const re = new RegExp(c.forbid);
      for (const f of world.files.filter((f) => under(f.rel, c.in ?? (world.project.source ?? "src")))) {
        if (!c.tests && isTest(f.rel)) continue;
        const lines = codeOnly(f.text, f.rel).split("\n");
        lines.forEach((line, i) => {
          if (re.test(line)) problems.push(`${f.rel}:${i + 1} breaks ${c.id ?? c.source}: ${c.because}`);
        });
      }
    }
    add("decisions", !problems.length, `${world.checks.length} enforced parts of decisions and rules`, problems);
  }

  if (world.layers) {
    const layers = world.layers.layers;
    const layerOf = (p) => Object.keys(layers).find((l) => under(p, layers[l].path));
    const problems = [];
    for (const f of world.src) {
      const own = layerOf(f.rel);
      if (!own) { problems.push(`${f.rel} belongs to no layer`); continue; }
      for (const ref of references(world, f)) {
        const target = layerOf(ref);
        if (target && target !== own && !(layers[own].may_use ?? []).includes(target)) {
          problems.push(`${f.rel} (${own}) uses ${ref} (${target}) - ${own} may use: ${(layers[own].may_use ?? []).join(", ") || "nothing"}`);
        }
      }
    }
    add("layers", !problems.length, `${Object.keys(layers).length} layers with allowed directions`, problems);
  }

  if (world.contexts) {
    const ctx = world.contexts.contexts;
    const ctxOf = (p) => Object.keys(ctx).find((c) => under(p, ctx[c].path));
    const problems = [];
    for (const f of world.src) {
      const own = ctxOf(f.rel);
      if (!own) continue;
      for (const ref of references(world, f)) {
        const target = ctxOf(ref);
        if (target && target !== own && !under(ref, ctx[target].api)) {
          problems.push(`${f.rel} (${own}) reaches into ${ref} - ${target} is only open through ${ctx[target].api}`);
        }
      }
    }
    add("contexts", !problems.length, `${Object.keys(ctx).length} bounded contexts, crossing only through their API`, problems);
  }

  if (world.changes.length) {
    const problems = [];
    for (const cr of world.changes) {
      if (cr.status !== "done") continue; // proposed or in progress: nothing to prove yet
      if (!world.tests.some((t) => t.text.includes(cr.id))) problems.push(`${cr.id} is done but no test names it`);
      const reqs = world.requirements?.map((r) => r.id) ?? [];
      for (const a of cr.affects) if (a.startsWith("REQ") && !reqs.includes(a)) problems.push(`${cr.id} affects ${a}, which is not in requirements.md`);
    }
    const done = world.changes.filter((c) => c.status === "done").length;
    add("changes", !problems.length, `${done} of ${world.changes.length} change requests done, each traced to a test`, problems);
  }

  for (const g of world.gates?.gates ?? []) {
    if (g.kind === "max-lines") {
      const problems = world.src
        .filter((f) => f.text.split("\n").length > g.max)
        .map((f) => `${f.rel} has ${f.text.split("\n").length} lines`);
      add(`gate ${g.id}`, !problems.length, g.title, problems);
    } else if (g.kind === "require") {
      const problems = g.files.filter((p) => !existsSync(join(world.root, p))).map((p) => `missing ${p}`);
      add(`gate ${g.id}`, !problems.length, g.title, problems);
    } else if (g.kind === "command" && tests) {
      const r = run(g.run, world.root);
      add(`gate ${g.id}`, r.ok, g.title, r.ok ? [] : [r.tail]);
    }
  }

  if (tests && world.project.test) {
    const r = run(world.project.test, world.root);
    add("tests", r.ok, `${world.project.test}`, r.ok ? [] : [r.tail]);
  }
  return results;
}

function run(cmd, cwd) {
  try {
    execSync(cmd, { cwd, stdio: "pipe", encoding: "utf8", shell: true });
    return { ok: true };
  } catch (e) {
    const tail = `${e.stdout ?? ""}${e.stderr ?? ""}`.trim().split("\n").slice(-8).join("\n");
    return { ok: false, tail };
  }
}

// ---------------------------------------------------------------- maturity

export const LEVELS = ["code only", "required", "domain-backed", "architected", "governed", "evolving"];

export function maturity(world, results) {
  const ok = (name) => results.find((r) => r.name === name)?.ok ?? false;
  const allOk = results.every((r) => r.ok);
  const rungs = [
    [1, "requirements with a test for each, and the tests green",
      world.requirements && ok("requirements") && (results.find((r) => r.name === "tests")?.ok ?? true)],
    [2, "a glossary the code follows", world.glossary && ok("glossary")],
    [2, "invariants, each protected by a test", world.invariants && ok("invariants")],
    [3, "at least one architecture decision", world.decisions.length > 0],
    [3, "layers or bounded contexts that the code keeps", (world.layers && ok("layers")) || (world.contexts && ok("contexts"))],
    [4, "AGENTS.md, rules and skills for the agent", world.agents && world.rules.length > 0 && world.skills.length > 0],
    [4, "gates, and everything green", world.gates && allOk],
    [5, "a change request, done and traced", world.changes.some((c) => c.status === "done") && ok("changes")],
  ];
  let level = 0;
  for (let l = 1; l <= 5; l++) {
    const missing = rungs.filter(([n, , met]) => n === l && !met).map(([, what]) => what);
    if (missing.length) return { level, name: LEVELS[level], next: missing };
    level = l;
  }
  return { level, name: LEVELS[level], next: [] };
}

// ---------------------------------------------------------------- command line

function report(dir, opts) {
  const world = loadWorld(dir);
  const results = check(world, opts);
  const m = maturity(world, results);
  console.log(`world-check  ${world.project.name}  (${world.project.stack ?? "?"})`);
  for (const r of results) {
    console.log(`${r.ok ? "PASS" : "FAIL"} ${r.name.padEnd(14)} ${r.detail}`);
    for (const p of r.problems) console.log(`     - ${p.split("\n").join("\n       ")}`);
  }
  console.log(`maturity L${m.level} ${m.name}${m.next.length ? `  -  next: ${m.next.join("; ")}` : ""}`);
  return results.every((r) => r.ok);
}

export function portfolio(dir, opts = { tests: false }) {
  return readdirSync(dir)
    .map((name) => join(dir, name))
    .filter((p) => existsSync(join(p, "world")))
    .sort()
    .map((p) => {
      const world = loadWorld(p);
      const results = check(world, opts);
      return { folder: basename(p), world, results, maturity: maturity(world, results) };
    });
}

const isMain = process.argv[1] && resolve(process.argv[1]) === resolve(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, "$1"));
if (isMain) {
  const args = process.argv.slice(2);
  const opts = { tests: !args.includes("--no-tests") };
  const pos = args.filter((a) => !a.startsWith("--"));
  if (args.includes("--portfolio")) {
    for (const p of portfolio(pos[0] ?? "steps", opts)) {
      const fails = p.results.filter((r) => !r.ok).length;
      console.log(`L${p.maturity.level} ${p.maturity.name.padEnd(14)} ${fails ? `${fails} failing` : "green    "}  ${p.folder}`);
    }
  } else {
    process.exit(report(pos[0] ?? ".", opts) ? 0 : 1);
  }
}
