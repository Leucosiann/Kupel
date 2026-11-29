---
name: osint
description: >-
  Conduct focus-agnostic Open-Source Intelligence (OSINT) investigations across
  technical infrastructure, digital selectors and public personas, organizations
  and corporate/charity registries, web archives and historical timelines,
  breaches and vulnerability exposure, public blockchains and open finance,
  academic publications, patents, court judgments and statutes, aviation and
  maritime telemetry, multilingual/multi-script sources, media, documents, and
  geolocation. Use when verifying claims, mapping public footprints, pivoting
  between open-source leads, correlating entities, or auditing unknowns from
  publicly accessible evidence. Skip for private internal codebase analysis or
  tasks requiring unauthorized access.
metadata:
  version: "0.9.1"
---

# OSINT Investigation Framework

Use this skill whenever conclusions depend on open-source evidence across
technical, identity, organizational, archival, media, or geospatial sources.
Its job is to **expand what you can query and combine**—surfacing high-signal
public APIs, protocols, datasets, search patterns, and local tools—while
keeping observations, inferences, and unknowns clearly separated. Respond in
the user's language while preserving verbatim source spellings, identifiers,
URLs, and technical terms.

## Tool Discovery & Operating Principles

- **Use every available capability.** Before guessing which local CLIs exist,
  run `python .agents/skills/osint/scripts/check_tools.py --family <family> --json`
  (or without `--family` once per session) to see installed tools and Python
  libraries in one call, and consult [references/local-tools.md](references/local-tools.md)
  for clean non-interactive JSON invocation flags. Leverage installed CLIs
  (`subfinder`, `dnsx`, `httpx`, `maigret`, `exiftool`, `ffprobe`, `yt-dlp`,
  `gau`, `tesseract`, etc.) over brittle ad-hoc scrapers; if a CLI is absent,
  never install software unprompted—hit the equivalent open HTTP/JSON API
  directly from each module's `§7 Toolbox`.
- **Match the user's scope.** Default to passive, unauthenticated open-source
  collection (DNS, RDAP, CT logs, public APIs, archives, registries, search);
  only run intrusive/active probing or interact with targets when explicitly
  part of the user's authorized scope.
- **Handle gates gracefully.** Do not bypass login walls, paywalls, CAPTCHAs,
  or access controls. Log the blocker (`Blocked`) and pivot immediately to open
  alternative sources via the Fallback Ladder.
- **No fabrication.** Never invent URLs, DNS records, coordinates, timestamps,
  or tool results. If a source cannot be fetched or verified, mark it `Unknown`.

## First-Contact Seed Triage

Before running broad searches, inspect the raw seed the user supplied:

1. **Extract literal observables.** Record exact spelling, format, casing,
   timestamps, domains, handles, embedded text, or file metadata without
   normalizing away information.
2. **Recognize multi-layered seeds.** A single input often spans multiple
   families (for example, a screenshot containing a social handle, a URL, and a
   street sign). List every distinct lead separately before choosing probes.
3. **Clarify ambiguity before guessing.** If the user says "investigate this
   person/company" with only a common name and no disambiguating context, ask
   or explicitly bound the search to candidate disambiguation instead of picking
   one arbitrary match.
4. **State the core questions.** Turn the request into a concise checklist of
   verifiable questions and the evidence class each answer requires.

## Route Only to Relevant References

Read only the reference file(s) required by the current seed and task. Do not
load unrelated modules.

| Seed / Task | Read Reference |
| :--- | :--- |
| Domain, subdomain, DNS, RDAP/WHOIS, IP/ASN, TLS cert, HTTP/HTML, tracking ID, public repo | [references/infrastructure.md](references/infrastructure.md) |
| Username/handle, email, phone format, public profile, bio, social network, person attribution | [references/selectors-and-people.md](references/selectors-and-people.md) |
| Image, video, audio, document metadata (PDF/Office), reverse visual search, geolocation, chronolocation | [references/media-and-location.md](references/media-and-location.md) |
| Company, nonprofit/charity, corporate registry, ownership/UBO/PSC, governance, officers, trademarks, filings | [references/organizations.md](references/organizations.md) |
| Deleted/edited pages, Wayback/CDX diffing, Common Crawl, historical continuity (`T1` vs. `T2`) | [references/archives-historical.md](references/archives-historical.md) |
| Data breach metadata, passive IP/web exposure, CVE/KEV/OSV advisories, ransomware leak claims | [references/breaches-and-exposure.md](references/breaches-and-exposure.md) |
| Bitcoin/EVM blockchain addresses, tx tracing, ENS/SNS, smart contracts, DeFi, open crowdfunding/grants | [references/financial-crypto.md](references/financial-crypto.md) |
| Researchers, papers, DOIs, ORCID/ROR, NSF/CORDIS grants, clinical trials, patents, court judgments, statutes | [references/academic-legal-patents.md](references/academic-legal-patents.md) |
| Aircraft tails, ICAO24 hex, ADS-B telemetry, airports, ships, IMO/MMSI/MID, open AIS, ports | [references/transport-telemetry.md](references/transport-telemetry.md) |
| Non-English jurisdictions, non-Latin scripts, transliteration variants, native legal/registry queries | [references/multilingual-search.md](references/multilingual-search.md) |
| Detecting & invoking installed local OSINT CLI tools cleanly (`--json` / `-silent` flags & mode rules) | [references/local-tools.md](references/local-tools.md) |
| Entity merging/disambiguation, conflicting sources, access-wall fallbacks, authority disputes, or full evidence reports | [references/epistemics-and-verification.md](references/epistemics-and-verification.md) |
| Multi-hop pivoting across ≥2 archetypes or optional structured playbooks (`triage`, `map`, `resolve`, `verify`, `compare`) | [references/pivot-and-workflows.md](references/pivot-and-workflows.md) |
| Full structured investigation deliverable | [resources/report-template.md](resources/report-template.md) |

*(Note: Skip `infrastructure.md` when only historical page/archive recovery is
needed without DNS/RDAP/CT/hosting analysis, and skip `organizations.md` when
only comparing first-party web legal notices without statutory registry checks.
Skip `pivot-and-workflows.md` for single-archetype tasks or when the user
already supplied fixed questions rather than open-ended multi-hop exploration.)*

For domains not yet covered by a dedicated module (such as jurisdiction-specific
local portal packs), apply the core loop and epistemic rules here plus
[references/epistemics-and-verification.md](references/epistemics-and-verification.md).

## Core Investigation Loop

1. **Frame:** Convert the request into 1–5 concrete questions with clear
   stopping criteria.
2. **Triage (Summary-First):** Run the highest-signal, lowest-noise passive
   lookup first (direct protocol query, exact-match search, or visual
   decomposition). For large results (hundreds of subdomains, certs, or posts),
   summarize counts and patterns before drilling into specific items.
3. **Log Evidence:** Assign sequential tags (`[E1]`, `[E2]`, ...) with exact
   source, UTC observation date/time, authority tier (`A1`–`A5`), and coverage.
4. **Pivot Deliberately:** Follow leads as deep as the open questions require,
   avoiding drift into unrelated entities. Keep observed links distinct from
   inferred links so multi-hop chains stay traceable.
5. **Handle Dead Ends Passively:** When a source returns a login wall, 404,
   redacted WHOIS, CDN IP, rate limit, or zero hits, record the coverage limit
   and apply the Fallback Ladder in
   [references/epistemics-and-verification.md](references/epistemics-and-verification.md#6-access-wall-and-dead-end-fallback-ladder).
6. **Verify and Corroborate:** Cross-check key conclusions against at least one
   independent source (watch for circular reporting where multiple sites copy
   the same origin). Actively look for contradicting facts before concluding.
7. **Audit Unknowns and Report:** Revisit every initial question. Mark each as
   **Answered**, **Partially Answered**, or **Unresolved**. Surface remaining
   unknowns, blockers, and contradictions explicitly.

## Non-Negotiable Epistemic Rules

Every factual claim in an investigation must respect these four rules (full
definitions in [references/epistemics-and-verification.md](references/epistemics-and-verification.md)):

1. **Separate 4 epistemic states:**
   - **Observed:** Directly seen in a primary/fetched record (`[E1]`).
   - **Derived:** Deterministically parsed or computed from an observation
     (e.g., EXIF extraction, IP-to-ASN mapping, shadow azimuth calculation).
   - **Inferred:** Correlated hypothesis across records (must state the logic
     and confidence basis).
   - **Unknown:** Unobserved, blocked, ambiguous, or contradictory.
2. **Grade source authority (`A1`–`A5`):**
   - `A1` Authoritative protocol / official registry (DNS, RDAP, CT logs, court/corp registry)
   - `A2` Primary first-party publication (official site, official repo, direct original media)
   - `A3` Preserved historical snapshot (Wayback Machine, archive services, historical DNS/CT)
   - `A4` Secondary / aggregator / reputable reporting (news, search snippets, third-party enrichers)
   - `A5` Unverified / user-generated / repost without clear provenance
3. **Coverage ≠ Absence:**
   `Partial`, `Blocked`, or `Not Checked` coverage **never** proves something
   does not exist. State bounded negative findings accurately (e.g., *"No
   matching record observed in crt.sh query on 2026-11-28"* rather than *"No
   subdomains exist"*).
4. **Never auto-merge identities on weak overlap:**
   Matching names, common handles, shared CDNs/IPs, or similar bios are
   **candidates**, not proof of shared identity. Apply the Entity Resolution
   criteria in [references/epistemics-and-verification.md](references/epistemics-and-verification.md#4-entity-resolution-framework).
5. **Respect temporal volatility:**
   Live web data changes or disappears. Record UTC dates on observations and
   never state a historical archive or cached snippet as current live state
   without verifying it live.

## Reporting Standard

- For **focused single-question tasks**, deliver a concise answer organized by:
  **Direct Answer** (with epistemic status), **Supporting Evidence (`[E#]`)**,
  and **Limitations / Unknowns**.
- For **multi-hop or broad investigations**, use
  [resources/report-template.md](resources/report-template.md).
- Keep observed facts, inferences, and unresolved gaps visibly separated in
  every deliverable. Never present an incomplete investigation as exhaustive.
