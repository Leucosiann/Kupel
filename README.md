<div align="center">

**English** · [Türkçe](README.tr.md)

# Kupel

### Focus-Agnostic OSINT Investigation Skill for AI Agents

**Give your agent live-verified open-source APIs, optional local OSINT CLIs, and an evidence-first investigation spine—with zero mandatory setup.**

[![Version](https://img.shields.io/badge/version-v0.9.2-2563EB?style=flat-square)](.agents/skills/osint/SKILL.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Antigravity_%7C_Claude_%7C_Codex_%7C_Cursor-111827?style=flat-square)](.agents/skills/osint/SKILL.md)
[![Zero Mandatory Deps](https://img.shields.io/badge/dependencies-zero_required-16A34A?style=flat-square)](docs/LOCAL-TOOLS.md)
[![Live Evals](https://img.shields.io/badge/live_agent_evals-14%2F14_passed-0EA5E9?style=flat-square)](docs/VALIDATION.md)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Modules & Capabilities](#modules--capabilities) · [Optional Local Tools](#optional-local-tools-bring-your-own-tools) · [Live Validation](#live-validation-highlights) · [Roadmap](#roadmap) · [Documentation](#documentation)

</div>

---

## Why Kupel?

Most OSINT prompt packs fail in one of two ways: they either turn into bloated, half-dead bookmark dumps, or they drown the model in restrictive rules while letting it hallucinate handles, conflate names, or mistake a Cloudflare CDN IP for a real server.

Inspired by the modular, evidence-first discipline of [REA (`morluto/rea`)](https://github.com/morluto/rea) and adapted specifically for open-source intelligence, **Kupel** works as a **capability multiplier** rather than a handcuff:

- **Live-Verified Sources & APIs First:** Every domain module ships a §7 Toolbox of real, smoke-tested free/open APIs, protocol queries, datasets, and search patterns so the agent reaches primary sources directly instead of guessing.
- **Bring-Your-Own-Tools (Optional Local CLIs):** Runs out of the box with zero installs via public APIs, and automatically leverages installed local OSINT CLIs (`exiftool`, `ffmpeg`, `yt-dlp`, `subfinder`, `maigret`, `gau`, etc.) via a fast one-call readiness probe (`check_tools.py`).
- **Evidence-First Epistemic Spine:** Separates **Observed**, **Derived**, **Inferred**, and **Unknown** facts with sequential `[E#]` tags, UTC timestamps, and 5-tier source authority (`A1`–`A5`)—catching circular reporting and AI search-summary hallucinations.
- **Built for Real OSINT Failure Modes:** Enforces **Coverage ≠ Absence**, 5-verdict **Entity Resolution** (preventing name/handle collisions and multi-tenant CDN/PaaS conflation), and a **Fallback Ladder** for login walls, `403`/WAF blocks, CAPTCHAs, and `502` outages.
- **Progressive Disclosure:** Compact `SKILL.md` (`162` lines) loads only the specific `references/*.md` module(s) required for the seed at hand.

---

## How It Works

```mermaid
flowchart LR
    A["Raw Seed(s)<br/>Domain / Handle / Photo / Org / URL"] --> B["First-Contact Triage<br/>& Tool Discovery (check_tools.py)"]
    B --> C["Load Relevant Module(s)<br/>Progressive Disclosure"]
    C --> D["Collect via Verified Open APIs<br/>& Optional Installed CLIs"]
    D --> E{"Gate / Blocker /<br/>Ambiguity?"}
    E -- "Yes" --> F["Fallback Ladder &<br/>Entity Resolution"]
    F --> D
    E -- "No" --> G["Evidence-Backed Report<br/>[E#] + Authority + Unknowns Ledger"]
```

---

## Quick Start

### 1. Clone into an Agent-Compatible Workspace

Kupel follows the standard `.agents/skills/<name>/SKILL.md` layout and is automatically discovered by **Antigravity**, **Claude Code**, **Codex**, **Cursor**, and `skills.sh`-compatible clients:

```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

### 2. Check Optional Local Tool Readiness (Read-Only)

```bash
python .agents/skills/osint/scripts/check_tools.py
```

### 3. Example Prompts to Try

- **Technical Infrastructure:** *"Map the public infrastructure, hosting/CDN architecture, certificate footprint, legal operator, and archive history of `example.org`."*
- **Identity & Entity Resolution:** *"Resolve whether handle `X`, domain `X.org`, and public social/code profiles using `X` belong to the same entity—handling collisions and login walls cleanly."*
- **Visual Geolocation & Chronolocation:** *"Inspect `path/to/photo.png`: triangulate its location with ≥3 independent landmarks, bound the capture year, and verify visible signage."*
- **Corporate & Registry Research:** *"Identify the exact legal entities, registry IDs, ownership/governance links, and domain boundaries separating organization `X` from its commercial subsidiary."*
- **Web Archive Forensics:** *"Verify domain continuity for `example.org` across its full archive history, pinpoint major platform migrations, and recover deleted legacy paths using raw `id_` replays."*

---

## Modules & Capabilities

| Module | Focus / Archetype | Key Live-Verified Sources, APIs & Capabilities |
| :--- | :--- | :--- |
| **[`infrastructure.md`](.agents/skills/osint/references/infrastructure.md)** | Structural / Technical | DoH DNS (`A`..`CAA`/`DS`/`_atproto`), thin→registrar RDAP, `crt.sh` & CertSpotter CT, **Shodan InternetDB**, **URLScan**, HackerTarget, RIPEstat, PeeringDB, npm/PyPI/Crates/Docker Hub, CDN/PaaS classification |
| **[`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md)** | Ambiguous / Identity | Entropy & collision defense, GitHub API + `.patch` commit emails, **Keybase** & OpenPGP HKP, Bluesky/Mastodon/WebFinger, HN Algolia, Stack Exchange, Gravatar, ORCID/OpenAlex, **WhatsMyName** JSON, WordPress API, soft vs. hard authwalls |
| **[`media-and-location.md`](.agents/skills/osint/references/media-and-location.md)** | Visual / Contextual | SHA-256 & EXIF/PDF/video metadata, visual decomposition, ≥3-landmark geolocation funnel, **Overpass QL**, Photon/OpenTopoMap, **Esri World Imagery Wayback**, **AWS 30 m DEM** (3D skylines), Wikimedia GeoSearch, **Open-Meteo Historical Weather**, solar geometry |
| **[`organizations.md`](.agents/skills/osint/references/organizations.md)** | Corporate & Charity | **GLEIF LEI** + Level 2 parent trees, **SEC EDGAR** REST/EFTS, IRS EO BMF & TEOS XML (`Range`), ProPublica, UK Companies House & Charity Commission, **EU VIES VAT**, **LittleSis**, **USASpending (`POST`)**, listed-issuer PSC exemptions & TR-1/13D, scanned-PDF fallbacks |
| **[`archives-historical.md`](.agents/skills/osint/references/archives-historical.md)** | Web Archives & History | Wayback CDX (`collapse=digest`, `warc/revisit` filter), gzip-safe raw `id_` replay + `X-Archive-Orig-*` headers, Availability API, **Common Crawl** Index & WARC byte-range, URLScan DOM history, domain continuity checks |
| **[`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md)** | Breach & Exposure | **HIBP** breach catalog, **XposedOrNot**, **Shodan InternetDB**, **URLScan**, **CISA KEV**, **MITRE CVE**, **OSV.dev**, **Ransomware.live** (`A5` claim verification), backport/unloaded-module CVE & API-scrape traps |
| **[`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md)** | Blockchain & Open Finance | Key-free **Mempool.space** (BTC), **Blockscout v2** (ETH/L2s) + **public L2 JSON-RPC** fallbacks, **DeFiLlama**, **OpenCollective** GraphQL, forward/reverse ENS checks, omnibus/mixer/homoglyph-poisoning guards |
| **[`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md)** | Research, Patents & Law | **OpenAlex**, **CrossRef**, **ORCID**, **ROR v2**, **arXiv**, **PubMed** / **Europe PMC**, **DataCite**, **NSF** / **CORDIS** / **ClinicalTrials v2**, **Google Patents**, **UK Case Law**, **HUDOC ECHR**, **EU Cellar SPARQL**, **Federal Register** |
| **[`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md)** | Aviation & Maritime | Open **adsb.lol** & **adsb.fi** (incl. `mil`/`ladd`/`pia`), **OpenSky**, **hexdb**, **OurAirports**, Finnish **Digitraffic AIS (`A1`)**, **VesselFinder**, **UN/LOCODE**, IMO/MMSI/ICAO24 validation, trustee/SPV & spoofing guards |
| **[`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md)** | Cross-Lingual OSINT | Native commercial & nonprofit registry tables (TR/DE/FR/NL/ES/RU/AR), diacritic/transliteration/name-order variants, Wikidata & GLEIF code resolvers, regional engines (Yandex, Naver, Baidu, Seznam) |
| **[`local-tools.md`](.agents/skills/osint/references/local-tools.md)** | Local CLI Playbook | Non-interactive JSON/quiet recipes for **28 CLIs** & **4 Python libs** (`local-only` / `passive` / `target-touching`) with direct API fallbacks |
| **[`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md)** | Core Spine | 4 epistemic states, `A1`–`A5` authority scale, AI-summary guardrails, 5-verdict Entity Resolution, contradiction handling, 7-blocker Fallback Ladder |
| **[`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md)** | Cross-Domain Playbooks | Cross-module pivot matrix + 5 focus-agnostic workflows (`triage-seed`, `map-entity-footprint`, `resolve-identity`, `verify-media-or-claim`, `compare-over-time`) |

---

## Optional Local Tools (Bring-Your-Own-Tools)

Kupel never installs software behind your back and never breaks when tools are absent. If you want faster bulk enumeration, video/EXIF forensics, or scanned-PDF OCR, start with the **Tier 1 Essentials** (full Windows/macOS/Linux commands for all 28 CLIs in [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md)):

| Tier 1 Tool | Role | Mode |
| :--- | :--- | :--- |
| **`exiftool`** | Deep EXIF/XMP/IPTC/PDF/Office metadata JSON | Local-only |
| **`ffmpeg` / `ffprobe`** | Video keyframe extraction & container/stream JSON | Local-only |
| **`yt-dlp`** | Full video/social metadata JSON without downloading | Passive |
| **`subfinder`** | Fast multi-source passive subdomain discovery | Passive |
| **`maigret`** | Cross-platform username dossier & JSON profile tags | Passive |

---

## Live Validation Highlights

Rather than relying on paper dry-runs, Kupel has been empirically tested on **14 fresh, independent live agent runs** (10 structured domain evals + 4 blind Hard external benchmarks, plus **75+ live endpoint smoke checks**), feeding every observed friction point back into the skill:

| # | Focus Tested | Public Target | Key Verified Outcome |
| :-: | :--- | :--- | :--- |
| 1 | Infrastructure (`infrastructure.md`) | `bellingcat.com` | Separated unrelated 2006 registrant (`Cliff One`), verified Cloudflare proxy, caught `crt.sh` lag & wildcard blind spot, established `A2 ↔ A2` GitHub tie & UK dormant entity |
| 2 | Identity & Resolution (`selectors-and-people.md`) | `gralhix` / `Sofia Santos` | Caught **2 AI search-summary hallucinations** (`@Gralhix` X inactive; empty `github.com/Gralhix` kept `Unresolved`), excluded 20 Automattic SANs, disambiguated UK barrister collision |
| 3 | Blind Geolocation (`media-and-location.md`) | Blind raw photo (no walkthroughs) | Triangulated 5 landmarks to Centro Comercial Vasco da Gama (`~38.7677° N, 9.0961° W`), bounded year `2019`, recovered blurred poster URL `www.tutankamon.pt` |
| 4 | Out-of-Module Spine *(before `organizations.md`)* | `Signal Technology Foundation` | Bypassed ProPublica 1-yr API lag by range-fetching `A1` TY2025 IRS Form 990 XML directly; surfaced sole-member control & exact `A2 ↔ A2` vs. absent `A1` cross-domain tie |
| 5 | Non-US Corporate (`organizations.md`) | `Raspberry Pi` Foundation & `Holdings plc` | Mapped 5 GLEIF LEIs (incl. Guernsey EBT & lapsed MidCo LEI), reconciled exact post-IPO stake (`41.28%` / `44.27%` concert party), caught cross-filing contradiction & 3-day RNS-vs-CH lag |
| 6 | 25-Yr Web Archives (`archives-historical.md`) | `owasp.org` & legacy wiki paths | Proved 25-year continuity (`2001`–`2026`), pinpointed 66h Jan 2020 MediaWiki→GitHub Pages cutover + Sept 2026 Vercel/Next.js migration, exposed 2 live policy/license contradictions |
| 7 | Breaches & Exposure (`breaches-and-exposure.md`) | `dropbox.com` / `trello.com`, `scanme.nmap.org`, `CVE-2021-44228`, `Brit Ltd` | Distinguished server breach vs. Trello API scrape despite identical HIBP `IsVerified: true`, flagged InternetDB backport/unloaded-module CVEs as `Inferred`, verified KEV+OSV, kept `incransom` leak strictly `A5 — Unverified` |
| 8 | Crypto & Multilingual (`financial-crypto.md` + `multilingual-search.md`) | `torproject.org` BTC/ETH, `webpack`, `wikimedia.de` | Verified Tor BTC/ETH + uncovered `0.675 ETH` on Optimism, disproved `50/50` Unicode-homoglyph ERC-20 address-poisoning spoofs & ENS squatter `torproject.eth`, reconciled `webpack`/OSC/OpenJS, and mapped German `e. V.` governance (`VR 23855 B`, `§ 26 BGB`) exposing 6 translation/GLEIF drift traps |
| 9 | Academic, Patents & Law (`academic-legal-patents.md`) | CRISPR `10.1126/science.1225829`, `US8697359B1` vs `US20140068797A1`, ECHR *Big Brother Watch*, GDPR, UK DPA 2018 | Rejected homonymous Charpentier ORCID (`0000-0001-8534-8388` w/ mis-synced bio paper), caught Google Patents `A4` assignee corruption (`"UC San Diego"`) via `A1` USPTO PDFs, verified ECHR `001-210077` + Cellar GDPR + UK DPA 2018 + `A1` CAFC precedential PDFs (`17-1907`, `22-1653`) |
| 10 | Aviation & Maritime (`transport-telemetry.md`) | `N628TS` / `a835af`, live 25 nm `LTFM`, `IMO 9811000` (*Ever Given*), Fintraffic `Digitraffic` AIS | Cross-checked `17` overlapping live `LTFM` flights across 3 ADS-B feeds, caught `hexdb` stale name/route & OurAirports `1.66 km` ARP offset, proved *Ever Given* Panama→Liberia reflag (`353136000`→`636026627`) via Wayback `id_`, and audited Fintraffic `FINLANDIA` 20-bit AIS ETA & bidirectional `"EEVAN<>FIHEL"` shuttle trap |
| 11–14 | Blind Hard Benchmarks (`media` + `archives` + `multilingual` + local CLIs) | Blind Gralhix **#019** (transcript), **#022** (JP port CCTV), **#029** (UK train reflection), **#030** (2007 DRC video) | **4/4 blind benchmark passes:** pinpointed `Moskee Okba Ibn Nafi` (`Gent`, ~13 m) from text only; verified Yamoto Port MOBOTIX (`202.239.224.34`, `38.40946, 141.24457`), recovered blue plate `56-36` & respected Facebook login gate on `31-20`; solved *The Fair Botanists* + **LNER Azuma Coach H, Seat 83** via 3D ray-tracing; located Bulengo 2007 tent (`-1.62372, 29.12710`) via `ffmpeg` audio, **Esri Wayback 2008 WV01**, and **3D DEM** |

Full details and exact `v0.1.0 → v0.9.2` fixes are documented in [docs/VALIDATION.md](docs/VALIDATION.md).

---

## Repository Structure

```text
.
├── README.md                                        # Project overview (English)
├── README.tr.md                                     # Proje özeti ve rehber (Türkçe)
├── docs/
│   ├── ARCHITECTURE.md                              # Design record, REA comparison & graduation path
│   ├── LOCAL-TOOLS.md                               # Optional Bring-Your-Own-Tools install guide (Tier 1–3)
│   ├── REVIEW.md                                    # Goals vs. implementation audit (TR)
│   ├── TODO.md                                      # Capability & source expansion roadmap (TR)
│   └── VALIDATION.md                                # Live agent evaluation logs & refinements
├── scripts/
│   └── validate_skill.py                            # Automated link, anchor & frontmatter validator
└── .agents/
    └── skills/
        └── osint/
            ├── SKILL.md                             # Concise entry point (162 lines)
            ├── scripts/
            │   └── check_tools.py                   # Zero-dependency CLI & Python readiness probe
            ├── references/                          # 13 on-demand modules (9 domain + 4 cross-cutting)
            └── resources/                           # Module blueprint & compact report template
```

---

## Roadmap

Next planned capability expansions (tracked in [docs/TODO.md](docs/TODO.md)):

- **Phase 4 — Pluggable Regional Packs:** Hybrid (dork + browser + global mirror) jurisdiction packs (`references/regions/tr.md`, `eu.md`, `us.md`).
- **Phase 5 — Lightweight Helper Scripts & Multi-Model Evals:** Zero-dependency passive helper scripts (`wayback_fetch.py`, `domain_triage.py`, `media_meta.py`) and cross-model benchmarks.

---

## Extending & Validating

To add a new OSINT family:
1. Copy [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md) into `.agents/skills/osint/references/<family>.md` (including a live-tested §7 Toolbox).
2. Add one routing row and update frontmatter `description` in [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md).
3. Add cross-domain pivot edges in [`.agents/skills/osint/references/pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md).
4. Validate links, `#heading` anchors, and frontmatter before committing:

```bash
python scripts/validate_skill.py
```

---

## Documentation

- [Architecture & Design Record](docs/ARCHITECTURE.md)
- [Optional Local Tools Guide](docs/LOCAL-TOOLS.md)
- [Live Validation Report](docs/VALIDATION.md)
- [Project Review & Gap Analysis (TR)](docs/REVIEW.md)
- [Capability & Source Roadmap / TODO (TR)](docs/TODO.md)
- [Türkçe README](README.tr.md)
