# Cross-Domain Pivot Matrix and Guided Workflows

Load this reference when chaining leads across multiple archetypes (e.g., from
an image to a domain to a persona) or when executing a structured multi-step
investigation workflow.

---

## 1. Cross-Domain Pivot Matrix

Every pivot hop must state **both** the exact supporting evidence `[E#]` and
whether the edge is **Observed** (direct link/record) or **Inferred**
(correlation hypothesis). Default maximum hop depth from seed: **2 hops**
(expand only if an open question explicitly requires it).

| Starting Fact | Pivot Mechanism | Resulting Lead | Target Module | Typical Tie Strength |
| :--- | :--- | :--- | :--- | :--- |
| Domain / Website | `/legal`, `security.txt`, `SOA`, HTML outbound links | Org legal name, registry ID, email, social handles | `organizations` / `selectors-and-people` | Observed (`A1`/`A2`) |
| Domain / Website | CT logs (`crt.sh`), DNS `TXT`/`MX`, unique analytics ID | Subdomains, SaaS stack, sister domains | `infrastructure` | Strong (verify non-CDN) |
| Organization / Filing | Subsidiary schedules, PSC/UBO, trademarks, official URLs | Related entities, directors/officers, domains | `organizations` / `selectors-and-people` / `infrastructure` | Strong (`A1` filing) |
| Custom-domain Email | Extract domain (`@example.org`) | Org site, MX/SPF, staff pages | `infrastructure` | Strong (`A1`/`A2`) |
| Freemail / Handle | Exact search, Git commits, PGP, Gravatar, bio links | Cross-platform accounts, personal site | `selectors-and-people` | Weak → Verify via Entity Resolution |
| Public Profile | Outbound personal URL + reverse link check | Domain + confirmed bidirectional tie | `infrastructure` | Strong if bidirectional |
| Public Profile | Avatar / banner / uploaded photo | Earlier uploads, other accounts, location | `media-and-location` | Corroborating (check stock/stolen) |
| Image / Video | Storefront text, domain watermark, sign URL | Business website, owner, domain | `infrastructure` | Observed (`A2`) |
| Image / Video | Watermark handle, credit, uploader, PDF author | Persona / photographer / creator | `selectors-and-people` | Weak → Corroborate |
| Image / Video | Visual landmarks + satellite / Street View | Triangulated coordinates + capture date | `media-and-location` | Confirmed if ≥3 landmarks match |
| Deleted URL / Old Page | Wayback CDX (`id_` raw replay), Common Crawl, historical DNS/CT | Prior owner, removed contacts, edited legal/bio text | `archives-historical` | `A3` (historical state only!) |
| Domain / IP / Email | HIBP catalog, XposedOrNot, InternetDB, URLScan, CISA KEV, OSV | Breach history, open services, candidate CVEs, threat claims | `breaches-and-exposure` | `A1` (KEV/OSV) / `A4` / `A5` (ransomware) |
| Crypto Address / ENS / Grant | `mempool.space`, Blockscout v2, OpenCollective, `/donate` pages | On-chain flows, treasury/fiscal host, verified `A2` attribution | `financial-crypto` / `organizations` | `A1` (ledger) / `Inferred` (ownership) |
| Researcher / Patent / Case | ORCID, ROR, OpenAlex, CrossRef, NSF/CORDIS, Google Patents, UK Case Law, HUDOC | Verified author/inventor graph, assignee lineage, judgments | `academic-legal-patents` / `organizations` | `A1` (grants/judgments) / `A2` / `A4` |
| Tail / ICAO24 / IMO / MMSI | `adsb.lol`, `adsb.fi`, OpenSky, `hexdb`, Digitraffic AIS, VesselFinder | Live telemetry, airframe/hull identity, owner/SPV/flag history | `transport-telemetry` / `organizations` / `media-and-location` | `A1` (gov AIS) / `A4` / `Inferred` (beneficial user) |
| Non-English Name / Org / Sign | Native legal terms, diacritic/script variants, Wikidata/GLEIF | Native `A1`/`A2` registries, local gazettes, regional indexes | `multilingual-search` → target module | Depends on retrieved primary source |

---

## 2. Five Focus-Agnostic Guided Workflows

Use these reusable playbooks for recurring investigation shapes regardless of
domain focus (cyber, due diligence, verification, research, or CTF).

### Workflow 1: `triage-seed` (Unfamiliar or Multi-Layered Starting Clue)
**Goal:** Turn a raw, ambiguous, or multi-modal clue into an evidence-backed
investigation plan without jumping to premature conclusions.

1. **Inventory literal observables** (exact strings, numbers, URLs, file hashes,
   visible text/objects in images) without altering original spelling.
2. **Split multi-layered seeds** into independent atomic leads (e.g., `Lead A: domain`, `Lead B: handle`, `Lead C: street sign`).
3. **Assess entropy and constraints** (collision risk for handles/names; CDN/redaction risk for infra; resolution/stripping risk for media).
4. **Formulate 1–5 concrete questions** and map each lead to its target reference module.
5. **Run one high-signal, summary-first probe per top lead** and report initial
   observations (`[E#]`), ranked next probes, and immediate unknowns.

---

### Workflow 2: `map-entity-footprint` (Bounded Pivot Expansion)
**Goal:** Map the verified public footprint of a domain, organization, or
public persona without drowning in noise or false positives.

1. **Anchor the seed** with authoritative/primary baseline facts (`A1`/`A2`)
   before pivoting outward.
2. **Hop 1 (Direct Observed Surface):** Enumerate immediate linked assets
   (subdomains/DNS/official repos for infra; bidirectional linked accounts/sites
   for personas; official filings/subsidiaries for orgs). Summarize large
   inventories before sampling.
3. **Hop 2 (Selective Corroborated Pivots):** Follow only high-entropy leads
   that answer an open question. Exclude shared CDNs, generic names, and
   unidirectional claims from confirmed links.
4. **Separate Confirmed vs. Candidate Footprint:** Place verified assets in the
   main footprint table and ambiguous/weak links in a separate *Candidates /
   Unresolved* list.
5. **Audit Coverage:** Explicitly list every gated, truncated, or unchecked
   surface so the footprint is never mistaken for exhaustive.

---

### Workflow 3: `resolve-identity` (Are X and Y the Same Entity?)
**Goal:** Rigorously test whether two selectors, profiles, domains, or records
belong to the same underlying actor.

1. **Profile `X` and `Y` independently first** (prevent confirmation bias by
   not assuming they match while collecting).
2. **Search for Strong Technical / Bidirectional Anchors** (`A1`/`A2` links
   pointing both ways, verified domain control, PGP fingerprint, official ID).
3. **Compare independent non-trivial dimensions** (unique avatar/media, rare
   handle structure, overlapping niche projects, consistent timeline/language).
4. **Actively test for contradictions** (incompatible timelines, distinct
   geographies/roles, impersonation/parody markers, recycled handles).
5. **Deliver an explicit verdict** using
   [epistemics-and-verification.md](epistemics-and-verification.md#4-entity-resolution-framework):
   `Confirmed Same Entity` | `Confirmed Related Entities` |
   `Probable Same Entity` | `Unresolved / Candidate` |
   `Confirmed Distinct Entities`, citing both supporting and contradicting `[E#]`.

---

### Workflow 4: `verify-media-or-claim` (Authenticity, Provenance, Place, Time)
**Goal:** Determine whether an image, video, document, or public claim is
genuine, accurately attributed, and accurately placed in time and space.

1. **Freeze and separate the claim from the artifact:** Write down what the
   caption/user *claims* (place, date, actor, event) separately from what the
   artifact *literally shows*.
2. **Trace provenance upstream:** Run full-frame and cropped reverse searches +
   metadata extraction to locate the earliest observable appearance (`A2`/`A3`).
   Check immediately for recycled older media or mirrored/cropped edits.
3. **Geolocate via Funnel + Triangulation:** Narrow Macro → Meso → Micro and
   verify ≥3 independent matching landmarks before confirming coordinates.
4. **Chronolocate via Bounds:** Establish lower bound (new features present) and
   upper bound (earliest upload or later demolished features), plus sun/weather
   checks if time of day matters.
5. **Compare Claim vs. Evidence:** Report clearly which parts of the claim are
   **Corroborated**, **Contradicted**, or **Unverified (`Unknown`)**.

---

### Workflow 5: `compare-over-time` (Historical Change & Continuity)
**Goal:** Establish what changed — and whether ownership/identity stayed
continuous — across two timestamps (`T1` vs. `T2`).

1. **Pin exact timestamps and sources** for both states (`T1` archive/CT/historical
   record `A3` vs. `T2` live observation `A1`/`A2`).
2. **Compare comparable dimensions only** (do not treat a missing field in a
   partial archive capture as proof the field was absent at `T1`).
3. **Check continuity anchors** (registrar/creation date stability, same legal
   entity, consistent account ID vs. handle reuse, continuous hosting/branding)
   to distinguish an *in-place update* from a *domain/handle takeover or
   re-registration*.
4. **Report concrete deltas** alongside unresolved intervals between `T1` and
   `T2` (`Unknown` interim state).
