<div align="center">

**English** · [Türkçe](README.tr.md)

# Kupel

### Focus-Agnostic OSINT Investigation Skill for AI Agents

[![Website](https://img.shields.io/badge/website-kupel.wtf-18181B?style=flat-square)](https://kupel.wtf)
[![Version](https://img.shields.io/badge/version-v0.9.2-2563EB?style=flat-square)](.agents/skills/osint/SKILL.md)
[![npm](https://img.shields.io/npm/v/kupel?style=flat-square&label=npm&color=CB3837)](https://www.npmjs.com/package/kupel)
[![PyPI](https://img.shields.io/pypi/v/kupel?style=flat-square&label=PyPI&color=3775A9)](https://pypi.org/project/kupel/)
[![crates.io](https://img.shields.io/crates/v/kupel?style=flat-square&label=crates.io&color=DEA584)](https://crates.io/crates/kupel)
[![Live Evals](https://img.shields.io/badge/live_evals-14%2F14_passed-0EA5E9?style=flat-square)](docs/VALIDATION.md)

<br>

<a href="https://kupel.wtf">
  <img src="docs/assets/kupel-banner.jpg" alt="Copperplate engraving of a porous bone-ash cupel separating a silver and gold bead from dark dross beside brass balance scales and iron tongs" width="720">
</a>

*Named after the bone-ash cupel that parts silver and gold from dross — Kupel assays open public records and keeps direct observations strictly separate from inference.*

<br>

[**Website (kupel.wtf)**](https://kupel.wtf) · [Quick Start](#quick-start) · [How It Works](#how-it-works) · [Modules](#modules) · [Epistemic Spine](#epistemic-spine) · [Optional Local Tools](#optional-local-tools) · [Live Validation](#live-validation) · [Documentation](#documentation)

</div>

---

## Overview

**Kupel** is a plain-Markdown open-source intelligence (OSINT) skill for AI agents (**Antigravity**, **Claude Code**, **Codex**, **Cursor**, and other `.agents/skills/` clients). It ships under [`.agents/skills/osint/`](.agents/skills/osint/SKILL.md) with a single zero-dependency Python readiness probe and **requires no server, no mandatory packages, and no paid API keys**.

> **Live Website:** Explore interactive graded assays, on-demand playbooks, and benchmark highlights at **[kupel.wtf](https://kupel.wtf)**.

Most OSINT prompt collections turn into stale link dumps or bury agents under rigid rules while still letting them hallucinate handles, conflate names, or mistake a Cloudflare proxy IP for an origin server. Kupel acts as a **capability and verification multiplier**:

- **Live-Verified Open APIs First:** Every domain module ships a smoke-tested `§7 Toolbox` of free, unauthenticated APIs, registries, protocols, and datasets so the agent queries primary records directly instead of relying on search snippets.
- **Progressive Disclosure:** A compact `162`-line [`SKILL.md`](.agents/skills/osint/SKILL.md) performs initial seed triage and loads only the exact domain playbook(s) needed for the current target.
- **Evidence-First Epistemic Spine:** Separates **Observed**, **Derived**, **Inferred**, and **Unknown** claims with sequential `[E#]` tags, UTC timestamps, and `A1`–`A5` authority grading.
- **Built for Real OSINT Failure Modes:** Enforces **Coverage ≠ Absence**, 5-verdict **Entity Resolution**, and a passive **Fallback Ladder** for login walls, `403`/WAF blocks, CAPTCHAs, and upstream outages.
- **Bring-Your-Own-Tools (Optional Local CLIs):** Runs out of the box via open HTTP APIs, and automatically detects local OSINT CLIs already on your machine (`exiftool`, `ffmpeg`, `yt-dlp`, `subfinder`, `maigret`, etc.) with clean non-interactive JSON invocation flags.

---

## Quick Start

### 1. Install the Skill (One Command)

Install directly into your current workspace (or globally with `-g`) using [`skills.sh`](https://skills.sh):

```bash
# Project-local install (.agents/skills/osint/)
npx skills add Leucosiann/Kupel

# Global install across all projects
npx skills add Leucosiann/Kupel -g
```

<details>
<summary>Alternative install methods (CLI / git clone)</summary>

**Manual clone:**
```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

**Via npm / PyPI / crates.io CLI (`kupel`):**
```bash
# Node.js (zero runtime deps)
npx kupel init          # or: npx kupel init -g

# Python (zero runtime deps)
pip install kupel
kupel init              # or: kupel init -g

# Rust / Cargo (zero runtime deps)
cargo install kupel
kupel init              # or: kupel init -g
```

</details>

### 2. Probe Optional Local Tools (Read-Only)

Check which optional OSINT CLIs and Python libraries are already available on your machine (nothing is installed or modified):

```bash
python .agents/skills/osint/scripts/check_tools.py
# or, if installed via pip/npx:
kupel check
```

### 3. Example Prompts

- **Infrastructure & Hosting:** *"Map the public infrastructure, hosting/CDN setup, certificate footprint, and legal operator of `example.org`."*
- **Visual Geolocation & Chronolocation:** *"Geolocate `photo.jpg` using at least three independent landmarks, bound the capture date, and list remaining unknowns."*
- **Entity Resolution:** *"Check whether `handle_x`, `example.org`, and public repositories under `handle_x` belong to the same entity, noting collisions and login walls."*
- **Corporate & Archives:** *"Trace the legal structure, registry filings, ownership links, and historical web continuity of organization `X` across its domain history."*
- **Crypto, Patents, or Telemetry:** *"Audit public on-chain balances for `0x...` across Ethereum and L2s (filtering address-poisoning spoofs), or verify tail number `N...` and its recent open ADS-B sightings."*

---

## How It Works

```mermaid
flowchart LR
    A["Raw Seed(s)<br/>Domain / Handle / Media / Org / ID"] --> B["First-Contact Triage<br/>& Tool Discovery (check_tools.py)"]
    B --> C["Progressive Disclosure<br/>Load Relevant Playbook(s)"]
    C --> D["Passive Collection<br/>Verified Open APIs & Local CLIs"]
    D --> E{"Gate, Blocker,<br/>or Collision?"}
    E -- "Yes" --> F["Fallback Ladder &<br/>Entity Resolution"]
    F --> D
    E -- "No" --> G["Graded Deliverable<br/>[E#] + A1-A5 + Unknowns Ledger"]
```

---

## Modules

[`SKILL.md`](.agents/skills/osint/SKILL.md) (`162` lines) handles triage, epistemic labeling, and routing. All modules under [`.agents/skills/osint/references/`](.agents/skills/osint/references/) load on demand (`2,464` total lines across the entire skill):

### Domain Playbooks (9)

| # | Module | Scope & Key Open Sources |
| :-: | :--- | :--- |
| 01 | [`infrastructure.md`](.agents/skills/osint/references/infrastructure.md) | DNS over HTTPS, thin/registrar RDAP, Certificate Transparency (`crt.sh`/CertSpotter), ASN/peering, Shodan InternetDB, URLScan, CDN vs. origin separation |
| 02 | [`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md) | Usernames, emails, PGP/Keybase, GitHub/GitLab/Bluesky/Mastodon public APIs, collision defense, entity disambiguation |
| 03 | [`media-and-location.md`](.agents/skills/osint/references/media-and-location.md) | Image/video/PDF metadata, visual decomposition, OSM/Overpass, Esri World Imagery Wayback, AWS 30 m DEM skylines, Open-Meteo historical weather |
| 04 | [`organizations.md`](.agents/skills/osint/references/organizations.md) | Corporate & charity registries (GLEIF, SEC EDGAR, IRS 990 XML, UK Companies House, EU VIES), UBO/PSC & DTR 5, public spending, scanned-PDF fallbacks |
| 05 | [`archives-historical.md`](.agents/skills/osint/references/archives-historical.md) | Wayback CDX & gzip-safe raw `id_` replays, `X-Archive-Orig-*` headers, Common Crawl WARC byte ranges, cross-era domain continuity |
| 06 | [`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md) | Breach catalogs (HIBP, XposedOrNot), passive IP/web exposure, CISA KEV, MITRE CVE, OSV, verifying uncorroborated `A5` leak claims |
| 07 | [`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md) | Bitcoin (`mempool.space`) & EVM/L2 explorers (Blockscout), public L2 JSON-RPC fallbacks, ENS checks, OpenCollective GraphQL, omnibus & address-poisoning traps |
| 08 | [`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md) | OpenAlex, CrossRef, ORCID, ROR, PubMed/Europe PMC, NSF/CORDIS grants, Google Patents + primary `A1` USPTO PDF checks, UK/EU Cellar/HUDOC/CAFC law APIs |
| 09 | [`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md) | Open ADS-B feeds (`adsb.lol`, `adsb.fi`, OpenSky), FAA registry & airport hygiene, Finnish Digitraffic AIS, IMO/MMSI/MID validation, reflag history |

### Cross-Cutting References & Templates (6)

| File | Purpose |
| :--- | :--- |
| [`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md) | 4 epistemic states, `A1`–`A5` authority tiers, 5-verdict Entity Resolution, and the passive Fallback Ladder |
| [`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md) | Multi-hop pivoting across archetypes and structured modes (`triage`, `map`, `resolve`, `verify`, `compare`) |
| [`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md) | Native legal/registry vocabulary across 7 languages, script/transliteration variants, and regional search patterns |
| [`local-tools.md`](.agents/skills/osint/references/local-tools.md) | Non-interactive JSON/silent invocation recipes for detected local OSINT CLIs |
| [`report-template.md`](.agents/skills/osint/resources/report-template.md) | Full structured report format with Evidence Ledger, Entity Matrix, and Unknowns Ledger |
| [`module-template.md`](.agents/skills/osint/resources/module-template.md) | Standard blueprint for authoring new domain playbooks |

---

## Epistemic Spine

Every factual claim in a Kupel investigation separates **what was directly seen** from **what was computed, inferred, or left blocked**:

| Epistemic State | Definition |
| :--- | :--- |
| **Observed** | Directly seen in a primary or fetched record (`[E#]`) with a UTC date |
| **Derived** | Deterministically parsed or computed from an observation (e.g., EXIF extraction, IP-to-ASN, DEM skyline projection) |
| **Inferred** | Correlated hypothesis across records, stating its explicit logic and confidence basis |
| **Unknown** | Unobserved, behind an auth/paywall (`Blocked`), ambiguous, or contradictory |

**Source Authority Tiers:** `A1` Authoritative protocol / statutory registry · `A2` Primary first-party publication · `A3` Preserved historical snapshot (Wayback, archives) · `A4` Secondary / aggregator / reporting (LLM search summaries never override `A1`/`A2`) · `A5` Unverified / user-generated claim.

**Non-Negotiable Guardrails:**
- **Coverage ≠ Absence:** `Partial`, `Blocked`, or `Not Checked` never proves non-existence.
- **No Auto-Merging on Weak Overlap:** Common handles, matching names, or shared CDN IPs stay candidates until corroborated.
- **Lawful Passive Gates:** Login walls, paywalls, and CAPTCHAs are logged as `Blocked` and pivoted passively via open alternatives rather than bypassed.

---

## Optional Local Tools

Every module runs with **zero local installs** using open HTTP APIs. If you already have OSINT tools installed, [`check_tools.py`](.agents/skills/osint/scripts/check_tools.py) discovers them in one read-only call — including live Windows Registry `PATH` entries while filtering out collisions such as Python's `httpx` library shim — and pairs them with clean CLI recipes in [`local-tools.md`](.agents/skills/osint/references/local-tools.md):

- **Media & Documents:** `exiftool`, `ffmpeg`/`ffprobe`, `yt-dlp`, `tesseract`, `zbarimg`, `pypdf`, `PIL`
- **Infrastructure & Recon:** `dig`, `whois`, `openssl`, `subfinder`, `dnsx`, `httpx` (ProjectDiscovery), `nuclei`, `gau`
- **Selectors & Identity:** `maigret`, `sherlock`, `holehe`

Kupel never installs software on its own. OS-specific installation instructions are in [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md).

---

## Live Validation

Changes are validated on fresh, independent live agent runs rather than static checklists; real operational friction is folded directly back into the modules. Across **14 / 14 live evaluations** (**10 structured domain runs** and **4 blind Hard Gralhix benchmarks**: `#019`, `#022`, `#029`, `#030`), Kupel has been verified end-to-end on real public targets (`v0.1.0` → `v0.9.2`):

| Eval | Focus / Benchmark | Target | Highlights Verified Live |
| :-: | :--- | :--- | :--- |
| **1–3** | Infra, Identity, Blind Geolocation | `bellingcat.com`, `gralhix`, Gralhix `#007` | Caught `crt.sh` 7-week lag & 2 AI search-summary hallucinations; blind-geolocated Lisbon landmark & bounded year `2019` |
| **4–6** | Corporate, Non-US Filings, Archives | `Signal`, `Raspberry Pi`, `owasp.org` | Range-fetched `A1` IRS 990 XML directly; reconciled 5 GLEIF LEIs & post-IPO stake; traced 25-year OWASP migration history |
| **7–8** | Breaches, Crypto & Multilingual | `Dropbox`/`Trello`/`CVE-2021-44228`, `Tor`/`webpack`/`Wikimedia DE` | Distinguished API scrape vs. server breach; discovered untouched Optimism ETH via L2 RPC fallback; caught 50/50 homoglyph address-poisoning spoofs |
| **9–10** | Academic/Patents/Law & Transport | `CRISPR`/`ECHR`/`GDPR`, `N628TS`/`LTFM`/`Ever Given`/`Digitraffic` | Caught Google Patents `A4` assignee corruption via `A1` USPTO PDF; cross-checked 17 live ADS-B tracks & proved Panama→Liberia vessel reflag |
| **11–14** | **4 Blind Hard Benchmarks** | Gralhix `#019`, `#029`, `#030`, `#022` | Solved zero-photo Belgian transcript (`#019`), 3D ray-traced UK train seat `Coach H Seat 83` (`#029`), aligned 2008 Esri Wayback + 30 m DEM skyline in DRC (`#030`), and geolocated Japanese port CCTV + logged Facebook-gated plate as `Blocked` (`#022`) |

Read the complete run logs and version refinements in [docs/VALIDATION.md](docs/VALIDATION.md) or browse interactive assay cards at [kupel.wtf](https://kupel.wtf/#assays).

---

## Extending and Checking

### Repository Layout

```text
Kupel/
├── .agents/skills/osint/
│   ├── SKILL.md                  # Triage, epistemic rules, progressive routing (162 lines)
│   ├── references/               # 9 domain playbooks + 4 cross-cutting references
│   ├── resources/                # Report & module authoring templates
│   └── scripts/check_tools.py    # Zero-dependency read-only local tool probe
├── scripts/validate_skill.py     # Validates frontmatter, links, anchors, and line counts
└── docs/                         # Architecture, validation logs, local tools, roadmap
```

### Adding a Module & Running the Validator

Start from [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md), wire a routing row into [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md), and verify all frontmatter, Markdown links, and heading anchors:

```bash
python scripts/validate_skill.py
```

---

## Documentation

| Document | Description |
| :--- | :--- |
| **[kupel.wtf](https://kupel.wtf)** | Official project website — interactive assays, playbooks, and benchmark overview |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Skill architecture, progressive disclosure, and design principles |
| [docs/VALIDATION.md](docs/VALIDATION.md) | Full 14-run live validation report and `v0.1.0`–`v0.9.2` refinements |
| [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md) | Optional OS-specific local CLI installation guide (Windows / macOS / Linux) |
| [docs/CHALLENGE-SOURCES.md](docs/CHALLENGE-SOURCES.md) | Curated external OSINT challenge and benchmark sources |
| [docs/TODO.md](docs/TODO.md) | Roadmap and planned regional packs / helper scripts (TR) |
| [docs/REVIEW.md](docs/REVIEW.md) | Design review and gap analysis notes (TR) |

---

<div align="center">

*Epistemic structure and progressive-disclosure layout adapted from [REA (`morluto/rea`)](https://github.com/morluto/rea).*

</div>
