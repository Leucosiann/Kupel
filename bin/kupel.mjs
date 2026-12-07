#!/usr/bin/env node
/**
 * Kupel — Focus-agnostic OSINT investigation skill & CLI for AI agents.
 * Zero runtime dependencies; Node.js >= 18.
 */

import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const PKG_ROOT = path.resolve(__dirname, "..");
const PKG_JSON = JSON.parse(
  fs.readFileSync(path.join(PKG_ROOT, "package.json"), "utf8"),
);
const SKILL_SRC = path.join(PKG_ROOT, ".agents", "skills", "osint");
const WEBSITE_URL = "https://kupel.wtf";
const REPO_URL = "https://github.com/Leucosiann/Kupel";

function printHelp() {
  console.log(`Kupel v${PKG_JSON.version} — Focus-Agnostic OSINT Investigation Skill for AI Agents

Usage:
  kupel init [--dir <path>] [--global|-g] [--force|-f]   Install skill into .agents/skills/osint/
  kupel check [check_tools.py options]                   Probe installed local OSINT CLIs (read-only)
  kupel info                                             Show version, bundled skill path, and modules
  kupel --version | -V                                   Print version
  kupel --help | -h                                      Show this help

Examples:
  npx kupel init                  # Install into current project's .agents/skills/osint/
  npx kupel init -g               # Install globally into ~/.agents/skills/osint/
  npx kupel check --json          # Inspect local OSINT CLIs as JSON

Website: ${WEBSITE_URL}
GitHub:  ${REPO_URL}`);
}

function countFiles(dir) {
  let count = 0;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.isDirectory()) {
      count += countFiles(path.join(dir, entry.name));
    } else if (entry.isFile()) {
      count += 1;
    }
  }
  return count;
}

function cmdInit(args) {
  let targetDir = process.cwd();
  let isGlobal = false;
  let force = false;

  for (let i = 0; i < args.length; i += 1) {
    const arg = args[i];
    if (arg === "-g" || arg === "--global") {
      isGlobal = true;
    } else if (arg === "-f" || arg === "--force") {
      force = true;
    } else if (arg === "--dir" && args[i + 1]) {
      targetDir = path.resolve(args[i + 1]);
      i += 1;
    } else if (arg === "-h" || arg === "--help") {
      printHelp();
      return 0;
    } else {
      console.error(`Unknown option for init: ${arg}`);
      return 1;
    }
  }

  if (!fs.existsSync(path.join(SKILL_SRC, "SKILL.md"))) {
    console.error(`Bundled skill not found at: ${SKILL_SRC}`);
    return 1;
  }

  const base = isGlobal ? os.homedir() : targetDir;
  const dest = path.join(base, ".agents", "skills", "osint");

  if (fs.existsSync(dest) && !force) {
    console.error(
      `Kupel skill already exists at: ${dest}\nPass --force to overwrite.`,
    );
    return 1;
  }

  if (fs.existsSync(dest)) {
    fs.rmSync(dest, { recursive: true, force: true });
  }

  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.cpSync(SKILL_SRC, dest, {
    recursive: true,
    filter: (src) => {
      const name = path.basename(src);
      return name !== "__pycache__" && !name.endsWith(".pyc") && name !== ".DS_Store";
    },
  });

  const fileCount = countFiles(dest);
  const scope = isGlobal ? "global" : "project";
  console.log(
    `Installed Kupel OSINT skill v${PKG_JSON.version} (${scope}, ${fileCount} files):`,
  );
  console.log(`  ${dest}`);
  console.log("\nNext steps:");
  console.log("  1. Check optional local OSINT CLIs:  npx kupel check");
  console.log(`  2. Browse playbooks & live assays:   ${WEBSITE_URL}`);
  return 0;
}

function cmdCheck(args) {
  const script = path.join(SKILL_SRC, "scripts", "check_tools.py");
  if (!fs.existsSync(script)) {
    console.error(`Tool probe not found at: ${script}`);
    return 1;
  }

  const candidates = process.platform === "win32" ? ["python", "py", "python3"] : ["python3", "python"];
  for (const bin of candidates) {
    const res = spawnSync(bin, [script, ...args], { stdio: "inherit" });
    if (!res.error) {
      return res.status ?? 0;
    }
  }

  console.error(
    "Python 3 was not found in PATH. Install Python 3 or run check_tools.py directly.",
  );
  return 1;
}

function cmdInfo() {
  const refsDir = path.join(SKILL_SRC, "references");
  const refs = fs.existsSync(refsDir)
    ? fs.readdirSync(refsDir).filter((f) => f.endsWith(".md")).sort()
    : [];

  console.log(
    `Kupel v${PKG_JSON.version} — Focus-Agnostic OSINT Investigation Skill for AI Agents`,
  );
  console.log(`Website:   ${WEBSITE_URL}`);
  console.log(`GitHub:    ${REPO_URL}`);
  console.log(`Skill dir: ${SKILL_SRC}`);
  console.log(`Modules (${refs.length} reference files):`);
  for (const name of refs) {
    console.log(`  - ${name}`);
  }
  return 0;
}

const args = process.argv.slice(2);
const cmd = args[0];

if (!cmd || cmd === "-h" || cmd === "--help") {
  printHelp();
  process.exit(0);
}
if (cmd === "-V" || cmd === "--version") {
  console.log(`kupel ${PKG_JSON.version}`);
  process.exit(0);
}
if (cmd === "init") {
  process.exit(cmdInit(args.slice(1)));
}
if (cmd === "check") {
  process.exit(cmdCheck(args.slice(1)));
}
if (cmd === "info") {
  process.exit(cmdInfo());
}

console.error(`Unknown command: ${cmd}\nRun "kupel --help" for usage.`);
process.exit(1);
