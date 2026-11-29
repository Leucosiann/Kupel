# OSINT Skill Architecture & Design Record

## 1. Purpose and Positioning

This project defines a **focus-agnostic, pure-skill OSINT investigation framework** modeled on the conceptual strengths of [REA (`morluto/rea`)](https://github.com/morluto/rea), adapted for the distinct operational realities of open-source intelligence.

**Design priority:** Prove a clean, resilient, lightweight **investigation skeleton** as a pure Agent Skill (`.agents/skills/osint/`) and validate it empirically on live, contrasting OSINT problems before investing in a CLI/MCP runtime or expanding into dozens of niche domains.

---

## 2. What We Adopt from REA vs. What We Adapt for OSINT

| Principle | In REA (Reverse Engineering) | In This OSINT Skill |
| :--- | :--- | :--- |
| **Entry point** | First-contact target routing by file/artifact format | First-contact **seed triage** by input class (multi-layered seeds supported) |
| **Tool neutrality** | Provider-neutral contracts over Ghidra/IDA/Hopper/TShark | **Source-neutral methodology**; tools/sources are swappable providers with declared limits |
| **Epistemic rigor** | Observed / Derived / Inferred / Unknown + Coverage + Authority | Same 4-way epistemic split + **5-tier OSINT Authority (A1–A5)** + **Coverage ≠ Absence** |
| **Open questions** | Residual Unknowns registry with supporting/contradicting IDs | Lightweight **Unknowns & Contradictions ledger** in every investigation |
| **Context economy** | Summary-first retained views + progressive `SKILL.md` → `references/` | Compact `SKILL.md` (<250 lines) + on-demand `references/*.md` + bounded-depth pivoting |
| **Use-case agnosticism** | Neutral primitives below + Guided Workflows above | Neutral archetype modules below + **5 focus-agnostic workflows** above |

### Three Structural Differences Unique to OSINT

1. **Identity Ambiguity (Entity Resolution):** Binaries have exact SHA-256 hashes; OSINT targets have colliding names, recycled handles, and impersonators. Merging two records into one entity requires explicit corroboration tiers rather than assumption.
2. **Temporal Volatility (Timestamping & Preservation):** Shipped bytes stay fixed; web pages vanish, profiles get edited, and DNS rotates. Every piece of evidence carries an `observed_at` UTC date/time and, where possible, archival fallback awareness.
3. **Hostile / Gated Collection Surface (Access-Wall Fallbacks):** OSINT constantly hits login walls, paywalls, rate limits, CAPTCHAs, privacy redactions, and deleted content. The skill never bypasses access controls; instead, it treats every block as a **Bounded Unknown** and provides a systematic **Fallback Ladder** to pivot around dead ends legally and passively.

### Why Pure-Skill Discipline (Not Heavy JSON Schemas) First

REA's cryptographic `ev_<sha256>` IDs and retained-view pointers work because a large TypeScript MCP runtime computes and enforces them automatically. Asking an LLM to manually maintain heavy JSON ledgers in pure text degrades reasoning quality and burns tokens. Therefore, the pure-skill layer uses **lightweight, human-and-LLM-native discipline**:
- Sequential evidence tags (`[E1]`, `[E2]`, ...) with exact source, UTC timestamp, and authority tier (`A1`–`A5`).
- Explicit separation of **Observed**, **Derived**, **Inferred**, and **Unknown**.
- Strict rule: `Blocked`, `Partial`, or `Not Checked` never equals proof of absence.

---

## 3. Repository & Skill Layout

```text
.
├── README.md                                        # English overview & installation
├── README.tr.md                                     # Turkish overview & usage guide
├── docs/
│   ├── ARCHITECTURE.md                              # This design record & extension roadmap
│   ├── LOCAL-TOOLS.md                               # Optional Bring-Your-Own-Tools install guide (Tier 1–3)
│   ├── REVIEW.md                                    # Project review & gap analysis
│   ├── TODO.md                                      # Capability & source-focused roadmap
│   └── VALIDATION.md                                # Live agent evaluation results & iterations
├── scripts/
│   └── validate_skill.py                            # Automated link, anchor & frontmatter validator
└── .agents/
    └── skills/
        └── osint/
            ├── SKILL.md                             # Entry point: tool discovery, triage, loop, routing
            ├── scripts/
            │   └── check_tools.py                   # Zero-dependency local CLI & Python readiness probe
            ├── references/
            │   ├── epistemics-and-verification.md   # Epistemic rules, entity resolution, fallbacks
            │   ├── pivot-and-workflows.md           # Cross-domain pivot matrix + 5 guided workflows
            │   ├── local-tools.md                   # Non-interactive CLI recipes & API fallbacks
            │   ├── multilingual-search.md           # Cross-lingual & multi-script search guide
            │   ├── infrastructure.md                # Archetype 1: Structural / Technical
            │   ├── selectors-and-people.md          # Archetype 2: Ambiguous / Identity
            │   ├── media-and-location.md            # Archetype 3: Visual / Contextual
            │   ├── organizations.md                 # Family 4: Corporate / Nonprofit Registries
            │   ├── archives-historical.md           # Family 5: Web Archives & Historical Timelines
            │   ├── breaches-and-exposure.md         # Family 6: Breach Metadata, CVE/KEV & Exposure
            │   ├── financial-crypto.md              # Family 7: Public Blockchains & Open Finance
            │   ├── academic-legal-patents.md        # Family 8: Research, Grants, Patents & Case Law
            │   └── transport-telemetry.md           # Family 9: Aviation ADS-B & Maritime AIS Telemetry
            └── resources/
                ├── module-template.md               # Canonical schema for future families
                └── report-template.md               # Compact evidence-backed report template
```

---

## 4. The Vertical-Slice Strategy (3 Contrasting Archetypes)

Rather than authoring 10 shallow categories upfront, Phase 1 validates the skeleton across **three maximally contrasting OSINT archetypes**:

1. **`infrastructure` (Deterministic / Structural):** Protocol-governed data (DNS, RDAP, CT logs, IP/ASN, HTTP/HTML, public code repos, archives). High precision, technical traps (CDNs, shared hosting, parked domains, redacted WHOIS).
2. **`selectors-and-people` (Probabilistic / Ambiguous Identity):** Handles, emails, phone patterns, public profiles, bios, interactions. High collision and false-positive risk; stress-tests **Entity Resolution** and **login-wall fallbacks**.
3. **`media-and-location` (Visual / Contextual / Iterative):** Photos, videos, documents, geolocation, chronolocation. Hypothesis-driven funnel reasoning; stress-tests **visual decomposition**, **triangulation**, and **provenance verification**.

Every future OSINT family maps structurally onto one (or a hybrid) of these three archetypes.

---

## 5. Extension Roadmap (Phase 2 Families)

Once the core skeleton is empirically validated on live exercises, additional mutually-exclusive families plug into `.agents/skills/osint/references/` using `resources/module-template.md` and one new routing row in `SKILL.md`:

| Planned Family | Status | Archetype Alignment | Core Scope |
| :--- | :---: | :--- | :--- |
| `organizations` | **Implemented (`v0.3.1`)** | Structural + Identity | Corporate/nonprofit registries, filings, officers/PSC/UBO, trademarks/patents, procurement, sanctions/PEP |
| `archives-historical` | **Implemented (`v0.4.1`)** | Structural + Provenance | Deep archival diffing, Wayback/CDX (`id_` raw replay, `X-Archive-Orig-*`), Common Crawl, historical DNS/CT/continuity timelines |
| `breaches-and-exposure` | **Implemented (`v0.8.1`)** | Structural + Threat | Breach metadata (HIBP/XposedOrNot), passive IP/web exposure (`InternetDB`/`URLScan`), CISA KEV, MITRE CVE, OSV, `A5` ransomware claim verification |
| `financial-crypto` | **Implemented (`v0.8.1`)** | Structural + Graph | Public blockchain ledgers (`mempool.space`, Blockscout EVM, public L2 JSON-RPC), ENS/SNS, DeFiLlama, OpenCollective, omnibus/mixer/homoglyph-poisoning traps |
| `multilingual-search` | **Implemented (`v0.8.1`)** | Cross-Cutting | Native legal/nonprofit/registry terms, transliteration/script variants, regional search engines, Wikidata/GLEIF code resolvers & translation-drift traps |
| `academic-legal-patents` | **Implemented (`v0.9.1`)** | Structural + Identity | OpenAlex, CrossRef/DOI CSL, ORCID, ROR, arXiv, PubMed (`efetch`)/Europe PMC (`core`), DataCite, NSF/CORDIS/ClinicalTrials, Google Patents + `A1` USPTO PDFs, UK Case Law/Legislation, HUDOC, EU Cellar REST/SPARQL, CAFC, Federal Register |
| `transport-telemetry` | **Implemented (`v0.9.1`)** | Structural + Geospatial | Aviation (`adsb.lol`, `opendata.adsb.fi`, OpenSky, `hexdb`, OurAirports, FAA `GET`), Maritime (Finnish Digitraffic AIS `A1` + 20-bit ETA, VesselFinder + Wayback reflag pivot, UN/LOCODE, ITU MID, IMO/MMSI/ICAO24 checksums) |
| `regions/<cc>` | Planned | Pluggable Locale Packs | Hybrid (dork + browser + global mirrors) jurisdiction packs (`tr.md`, `eu.md`, `us.md`) |

---

## 6. Future Graduation Path to CLI / MCP (Optional)

If this skill later grows an executable backend (like REA's MCP + CLI), the conceptual layers map 1:1 without redesign:
- `[E1]` inline citations → immutable `Evidence` objects with digests and retained views.
- `Coverage` prose → structured `{ status, examined, total, next_cursor, limitations }`.
- `references/*.md` workflows → provider-neutral MCP tool families + `guided_workflows` prompts.
- Source tables → pluggable read-only providers (RDAP, crt.sh, DNS, ExifTool, Wayback CDX, OpenStreetMap/Overpass, etc.) with explicit capability & rate-limit declarations.
