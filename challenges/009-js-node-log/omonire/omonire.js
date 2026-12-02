#!/usr/bin/env node
/**
 * Challenge 009 - JavaScript Node Log (advanced edition)
 * =====================================================
 * Author : @omonire
 * Track  : 1 (JavaScript / Node) | Level: Any
 *
 * Requirements covered:
 *   * Node.js script (.js), no HTML
 *   * Accepts input (CLI flags, positional args, or defaults)
 *   * Clean, readable console logs
 *   * Heavy template-literal formatting
 *
 * Going advanced:
 *   * ANSI-coloured box-drawn dashboard (auto-off when piped/NO_COLOR)
 *   * Width-aware padding (emoji count as 2 columns)
 *   * Deterministic skill bars via djb2 hash (no fake Math.random)
 *   * Runtime section: node, platform, pid, uptime, RSS, heap, timestamps
 *   * --json flag dumps the same report as structured JSON
 *
 * Run:
 *   node omonire.js
 *   node omonire.js "Ada Lovelace" "Analyst"
 *   node omonire.js --name Ada --role Analyst
 *   node omonire.js --json
 */

"use strict";

const USE_COLOR = Boolean(process.stdout.isTTY) && !process.env.NO_COLOR;

const paint = (code, text) =>
  USE_COLOR ? `\x1b[${code}m${text}\x1b[0m` : String(text);
const bold = (t) => paint("1", t);
const dim = (t) => paint("2", t);
const cyan = (t) => paint("36", t);
const green = (t) => paint("32", t);
const yellow = (t) => paint("33", t);
const magenta = (t) => paint("35", t);

const stripAnsi = (s) => s.replace(/\x1b\[[0-9;]*m/g, "");
const charWidth = (cp) =>
  /[\u{1F000}-\u{1FFFF}\u{2600}-\u{27BF}]/u.test(cp) ? 2 : 1;
const width = (s) =>
  [...stripAnsi(s)].reduce((w, cp) => w + charWidth(cp), 0);
const pad = (s, n) => s + " ".repeat(Math.max(0, n - width(s)));
const center = (s, n) => {
  const left = Math.max(0, Math.floor((n - width(s)) / 2));
  return " ".repeat(left) + s + " ".repeat(Math.max(0, n - width(s) - left));
};

const W = 56;

// ------------------------------------------------------------- arguments

function parseArgs(argv) {
  const opts = { name: null, role: null, json: false };
  const positional = [];

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--json") opts.json = true;
    else if (arg === "--name") opts.name = argv[++i];
    else if (arg.startsWith("--name=")) opts.name = arg.slice(7);
    else if (arg === "--role") opts.role = argv[++i];
    else if (arg.startsWith("--role=")) opts.role = arg.slice(6);
    else if (!arg.startsWith("-")) positional.push(arg);
  }

  opts.name = opts.name ?? positional[0] ?? "Omonire";
  opts.role = opts.role ?? positional[1] ?? "Full-Stack Developer";
  return opts;
}

// --------------------------------------------------------------- helpers

/** djb2 string hash -> deterministic 55..95% "proficiency". */
const hash = (s) => {
  let h = 5381;
  for (const ch of s) h = ((h << 5) + h + ch.charCodeAt(0)) >>> 0;
  return h;
};
const skillPct = (skill) => 55 + (hash(skill) % 41);

const bar = (pct, len = 26) => {
  const filled = Math.max(0, Math.min(len, Math.round((pct / 100) * len)));
  const on = "\u2588".repeat(filled);
  const off = "\u2591".repeat(len - filled);
  return USE_COLOR ? green(on) + dim(off) : on + off;
};

const section = (title) => {
  const label = ` ${title} `;
  const rest = Math.max(0, 48 - label.length);
  console.log(`\n${dim("\u2500\u2500" + label + "\u2500".repeat(rest))}`);
};

const row = (key, value) =>
  `  ${dim(pad(key, 12))}\u2502 ${value}`;

const mb = (bytes) => `${(bytes / 1048576).toFixed(1)} MB`;

const uptimeHms = () => {
  const s = Math.floor(process.uptime());
  const hh = String(Math.floor(s / 3600)).padStart(2, "0");
  const mm = String(Math.floor((s % 3600) / 60)).padStart(2, "0");
  const ss = String(s % 60).padStart(2, "0");
  return `${hh}:${mm}:${ss}`;
};

// ---------------------------------------------------------------- report

function buildReport(opts) {
  const mem = process.memoryUsage();
  const skills = ["JavaScript", "Python", "HTML", "CSS", "Node.js", "Git"];
  return {
    generatedAt: new Date().toISOString(),
    profile: {
      name: opts.name,
      role: opts.role,
      level: 9,
      online: true,
      stack: skills,
    },
    skills: skills.map((name) => ({ name, proficiency: skillPct(name) })),
    runtime: {
      node: process.version,
      platform: `${process.platform}/${process.arch}`,
      pid: process.pid,
      uptime: uptimeHms(),
      memoryRss: mb(mem.rss),
      memoryHeap: mb(mem.heapUsed),
      timestampLocal: new Date().toLocaleString(),
      timestampUtc: new Date().toISOString(),
    },
  };
}

// ----------------------------------------------------------------- print

function banner(report) {
  const rule = "\u2500".repeat(W);
  console.log(`\n\u256d${rule}\u256e`);
  console.log(`\u2502${center(bold(" DEV TEMPO LOGGER ") + dim("v1.0.0"), W)}\u2502`);
  console.log(`\u2502${center(cyan(report.runtime.timestampLocal), W)}\u2502`);
  console.log(`\u2570${rule}\u256f`);
}

function printReport(report) {
  banner(report);

  section("PROFILE");
  console.log(row("Name", bold(report.profile.name)));
  console.log(row("Role", magenta(report.profile.role)));
  console.log(row("Level", yellow(`L${report.profile.level}`)));
  console.log(row("Status", report.profile.online ? green("\u25cf online") : dim("\u25cb offline")));

  section("SKILLS");
  for (const s of report.skills) {
    console.log(`  ${cyan(pad(s.name, 14))} ${bar(s.proficiency)} ${dim(`${s.proficiency}%`)}`);
  }

  section("RUNTIME");
  console.log(row("Node", report.runtime.node));
  console.log(row("Platform", report.runtime.platform));
  console.log(row("PID", String(report.runtime.pid)));
  console.log(row("Uptime", report.runtime.uptime));
  console.log(row("RSS", report.runtime.memoryRss));
  console.log(row("Heap", report.runtime.memoryHeap));
  console.log(row("UTC", dim(report.runtime.timestampUtc)));

  const rule = "\u2500".repeat(W);
  console.log(`\n\u255a${rule}\u255d`);
  console.log(`${center(green("\u2713 logged - keep building, " + report.profile.name + "."), W)}`);
  console.log(`${center(dim("BUILD. TEST. SECURE. IMPROVE. REPEAT."), W)}\n`);
}

// ------------------------------------------------------------------ main

const opts = parseArgs(process.argv.slice(2));
const report = buildReport(opts);

if (opts.json) {
  console.log(JSON.stringify(report, null, 2));
} else {
  printReport(report);
}
