# OSINT Investigation Skill

A focus-agnostic, pure-skill Open-Source Intelligence (OSINT) investigation framework for AI agents—inspired by the epistemic and modular discipline of [REA (`morluto/rea`)](https://github.com/morluto/rea), built lightweight for pure skill execution first.

## What Makes It Different

Most OSINT prompts degrade into bloated tool/bookmark lists or hallucinated guesses. This skill enforces an **evidence-first investigation spine**:

- **First-Contact Seed Triage:** Decomposes raw, ambiguous, or multi-layered inputs (domains, handles, screenshots, documents, organization names) before choosing passive probes.
- **4-Way Epistemic Separation:** Strictly separates **Observed**, **Derived**, **Inferred**, and **Unknown** facts with sequential `[E#]` citations and UTC timestamps.
- **5-Tier Source Authority (`A1`–`A5`):** Grades authoritative protocols/registries (`A1`) vs. primary publications (`A2`) vs. archives (`A3`) vs. aggregators/mirrors (`A4`) vs. unverified reposts (`A5`), with explicit circular-reporting and AI-search-summary guardrails.
- **Coverage ≠ Absence:** `Partial`, `Blocked`, or `Not Checked` never equals proof of non-existence.
- **Strict Entity Resolution:** Prevents false conflation (common names, handle collisions, unidirectional impersonation, multi-tenant CDNs/PaaS certificates).
- **Access-Wall Fallback Ladder:** Never bypasses login walls, paywalls, or CAPTCHAs; logs the blocker and pivots passively to lawful open alternatives.
- **Progressive Disclosure:** Compact entry file (`SKILL.md`, <150 lines) routes on demand to focused `references/*.md` modules.

## Structure

```text
.agents/skills/osint/
├── SKILL.md                                # Entry point: tool discovery, triage, loop, routing
├── scripts/
│   └── check_tools.py                      # Zero-dependency local CLI & Python readiness probe
├── references/
│   ├── epistemics-and-verification.md      # Epistemic tiers, entity resolution, fallbacks
│   ├── pivot-and-workflows.md              # Cross-domain pivot matrix + 5 guided workflows
│   ├── local-tools.md                      # Optional Bring-Your-Own-Tools CLI recipes & fallbacks
│   ├── infrastructure.md                   # Archetype 1: Structural / Technical
│   ├── selectors-and-people.md             # Archetype 2: Ambiguous / Identity
│   ├── media-and-location.md               # Archetype 3: Visual / Contextual / Geolocation
│   ├── organizations.md                    # Phase 2 Family 1: Corporate / Nonprofit Registries
│   └── archives-historical.md              # Phase 2 Family 2: Web Archives & Historical Timelines
└── resources/
    ├── module-template.md                  # Blueprint for adding new families
    └── report-template.md                  # Compact evidence & unknowns ledger template
```

## Documentation

- [Architecture & Design Record](docs/ARCHITECTURE.md) — REA comparison, vertical-slice design, Phase 2 extension roadmap, and optional future CLI/MCP graduation path.
- [Optional Local Tools Guide](docs/LOCAL-TOOLS.md) — Bring-Your-Own-Tools Tier 1–3 install commands (Windows/macOS/Linux) and `check_tools.py` readiness probe.
- [Live Validation Report](docs/VALIDATION.md) — Empirical agent evaluations across 6 real OSINT scenarios (infrastructure, identity, blind geolocation, US & UK corporate/charity registries, and 25-year web archive forensics) and exact v0.1.0 → v0.4.1 refinements.
- [Project Review & Gap Analysis (TR)](docs/REVIEW.md) — Comparison of project goals vs. current implementation, line-by-line audit findings, and gap analysis.
- [Capability & Source Roadmap / TODO (TR)](docs/TODO.md) — Actionable TODO list focused on expanding concrete APIs, open sources, and tools available to the LLM without over-restricting it.
- [Türkçe Özet ve Rehber](README.tr.md) — Turkish overview of the architecture, usage, and extension path.

## Using the Skill

Because the skill follows the standard `.agents/skills/<name>/SKILL.md` layout, compatible agents (Antigravity, Claude Code, Codex, Cursor, `skills.sh`) discover it automatically from this workspace.

Example prompts:
- *"Investigate the public infrastructure, legal operator, and archive history of `example.org` passively."*
- *"Resolve whether handle `X`, domain `X.org`, and public profiles using `X` belong to the same entity."*
- *"Analyze this photo (`path/to/photo.png`): geolocate it with landmark triangulation, bound the capture year, and verify visible signage."*

## Extending to New Families

To add a Phase 2 family (e.g., `organizations`, `archives-historical`, `financial-crypto`, `transport-telemetry`, `regional-registries`):
1. Copy `.agents/skills/osint/resources/module-template.md` into `.agents/skills/osint/references/<family>.md`.
2. Add one routing row in `.agents/skills/osint/SKILL.md`.
3. Add cross-domain pivot edges in `.agents/skills/osint/references/pivot-and-workflows.md`.
4. Validate empirically on a real, lawful public case before marking stable.
