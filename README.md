# Kupel

[Türkçe](README.tr.md)

Kupel is an open-source intelligence (OSINT) skill for AI agents (Antigravity, Claude Code, Codex, Cursor, and other `.agents/skills/` clients). It ships as plain Markdown and a small zero-dependency Python probe under [`.agents/skills/osint/`](.agents/skills/osint/SKILL.md).

It requires no server, no mandatory packages, and no paid API keys. When given a domain, handle, image, video, wallet, company, aircraft, vessel, or legal citation, the agent loads only the relevant domain playbook, queries live-checked open endpoints (or local CLIs already on your machine), and keeps direct observations, inferences, and access blockers separate.

## Setup

Clone the repository into a workspace your agent reads, or copy `.agents/skills/osint/` into an existing project:

```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

Optionally check which local OSINT CLIs and Python libraries are already available (read-only; nothing is installed):

```bash
python .agents/skills/osint/scripts/check_tools.py
```

Example prompts:

- *"Map the public infrastructure, hosting/CDN setup, certificate footprint, and legal operator of `example.org`."*
- *"Geolocate `photo.jpg` using at least three independent landmarks, bound the capture date, and list remaining unknowns."*
- *"Check whether `handle_x`, `example.org`, and the public repositories under `handle_x` belong to the same entity, noting any collisions or login walls."*

## Modules

[`SKILL.md`](.agents/skills/osint/SKILL.md) (162 lines) handles initial triage, evidence labeling, and routing. Domain modules under [`.agents/skills/osint/references/`](.agents/skills/osint/references/) load on demand:

| Module | Scope |
| :--- | :--- |
| [`infrastructure.md`](.agents/skills/osint/references/infrastructure.md) | DNS over HTTPS, RDAP, Certificate Transparency, ASN/peering, passive host/port/scan metadata, CDN vs. origin checks |
| [`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md) | Usernames, emails, PGP/Keybase, public code/social APIs, collision defense, entity resolution |
| [`media-and-location.md`](.agents/skills/osint/references/media-and-location.md) | Image/video/document metadata, visual decomposition, OSM/Overpass, archival satellite imagery, 30 m DEM skylines, historical weather |
| [`organizations.md`](.agents/skills/osint/references/organizations.md) | Corporate and charity registries (GLEIF, SEC, IRS 990, Companies House, EU VIES), ownership/PSC, public spending, scanned-PDF fallbacks |
| [`archives-historical.md`](.agents/skills/osint/references/archives-historical.md) | Wayback CDX and raw `id_` replays, `X-Archive-Orig-*` headers, Common Crawl WARC ranges, domain continuity across eras |
| [`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md) | Breach catalogs (HIBP, XposedOrNot), passive IP/web exposure, CISA KEV, MITRE CVE, OSV, verifying uncorroborated leak claims |
| [`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md) | Bitcoin and EVM/L2 explorers, public L2 JSON-RPC fallbacks, ENS reverse checks, OpenCollective ledgers, omnibus and address-poisoning traps |
| [`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md) | OpenAlex, CrossRef, ORCID, ROR, PubMed/Europe PMC, NSF/CORDIS grants, Google Patents + primary PDF checks, UK/EU/ECHR/US open law APIs |
| [`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md) | Open ADS-B feeds (`adsb.lol`, `adsb.fi`, OpenSky), aircraft/airport hygiene, Finnish Digitraffic AIS, IMO/MMSI/MID validation, reflag history |

Four cross-cutting files support the domain modules: [`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md) (evidence tiers `A1`–`A5`, entity resolution verdicts, fallback ladder), [`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md), [`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md), and [`local-tools.md`](.agents/skills/osint/references/local-tools.md).

## Optional Local Tools

Every module works with zero local installs via open HTTP APIs. If you already have CLIs such as `exiftool`, `ffmpeg`/`ffprobe`, `yt-dlp`, `subfinder`, or `maigret`, `check_tools.py` detects them (including live Windows Registry `PATH` entries) and hands the agent non-interactive JSON invocation flags. Kupel never installs software on its own.

Install instructions by OS are in [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md).

## Validation

Changes are tested on independent live agent runs rather than static checklists, and operational friction found during runs is folded back into the modules. Across **14 live evaluations** (10 domain evaluations and 4 blind Gralhix exercises: `#019`, `#022`, `#029`, `#030`), the skill has been verified on real public targets, including cases where live sites returned `403`, search summaries hallucinated facts, third-party mirrors corrupted assignees, or a target sat behind a login wall (logged as blocked rather than guessed).

Full evaluation logs and version refinements (`v0.1.0` through `v0.9.2`) are in [docs/VALIDATION.md](docs/VALIDATION.md).

## Extending and Checking

To add a domain module, start from [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md), wire a routing row into [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md), and verify all links, heading anchors, and frontmatter:

```bash
python scripts/validate_skill.py
```

## Documentation

- [Architecture & design notes](docs/ARCHITECTURE.md)
- [Live validation report](docs/VALIDATION.md)
- [Optional local tools guide](docs/LOCAL-TOOLS.md)
- [Roadmap / TODO (TR)](docs/TODO.md)
- [Review notes (TR)](docs/REVIEW.md)

*Epistemic structure and progressive-disclosure layout adapted from [REA (`morluto/rea`)](https://github.com/morluto/rea).*
