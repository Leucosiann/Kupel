# Live Agent Validation Report

Following the evaluation discipline of [REA (`morluto/rea`)](https://github.com/morluto/rea) — *"a scripted tool sequence does not establish agent selection; that claim requires an actual agent evaluation"* — the OSINT skill skeleton was validated empirically using **four fresh, independent subagents** across real, lawful, publicly accessible OSINT investigations.

- **Validation Date (UTC):** 2026-11-28
- **Test Design:** Each subagent received **only** `.agents/skills/osint/SKILL.md` and the raw investigation prompt (zero walkthroughs, zero ground-truth hints). Each run was graded on (1) progressive-disclosure routing accuracy, (2) epistemic & authority rigor, (3) lawful passive fallback handling, (4) ground-truth accuracy, and (5) real operational friction.

---

## 1. Summary of Live Evaluations

| Eval | Skill Version | Archetype / Focus Tested | Target (Public / Lawful) | Routing | Ground Truth / Accuracy | Real Blockers Pivoted Passively |
| :-: | :---: | :--- | :--- | :---: | :--- | :--- |
| **1** | `0.1.0` | **Structural / Technical** (`infrastructure.md`) | `bellingcat.com` (infra, CT, legal entity, GitHub link, Wayback history) | Exact (4 files; skipped 3 unrelated) | **Pass (5/5 questions)** — caught unrelated 2006 registrant (`Cliff One`), Cloudflare `AS13335` proxy, `is_verified: false` on GitHub → 3 live outbound links, circular NL KvK search hits, UK Companies House `A1` dormant company, `crt.sh` 7-week lag & wildcard blind spot (`uk.bellingcat.com`) | GoDaddy RDAP privacy proxy, Cloudflare CDN, `crt.sh` lag/rate-limit, Dutch KvK gated API, Wayback `/about*` timeout |
| **2** | `0.1.0` | **Ambiguous / Identity** (`selectors-and-people.md`) | `gralhix`, `gralhix.com`, `Sofia Santos` (footprint, entity resolution, login-wall fallbacks) | Exact (6 files; skipped `media-and-location.md`) | **Pass (3/3 questions)** — caught **2 AI `search_web` hallucinations** (`@Gralhix` X actually inactive; `github.com/Gralhix` actually 0-repo empty account kept `Unresolved`), excluded 20 Automattic SAN domains, surfaced unrelated UK barrister `Sofia Santos` collision | LinkedIn & X soft authwalls, Instagram hard authwall, Discord gate, Reddit `403`, Buy Me a Coffee `403`, CIR `403`, `crt.sh` `502` |
| **3** | `0.1.0` | **Visual / Contextual / Blind Geolocation** (`media-and-location.md`) | Blind raw photo (`eval_media_01.png` — public OSINT Exercise #007, stripped filename, no walkthrough search) | Exact (loaded `infrastructure.md` only after URL pivot; skipped `selectors`) | **Pass (3/3 ground-truth answers solved blind)** — triangulated 5 landmarks to Centro Comercial Vasco da Gama east entrance (`~38.7677° N, 9.0961° W`), bounded year `2019` (disproving both `2017` and `2020`), verified blurred poster link `www.tutankamon.pt` via 8-tier official graphic match + Wayback | Overpass timeout, Wayback CDX `503`, live Blueticket image timeout, expired TLS cert on `bluegazine`, `rdap.dns.pt` failure, `crt.sh` `502` |
| **4** | `0.2.0` | **Out-of-Module Focus-Agnosticism** *(uncovered domain: Corporate / Nonprofit Filings)* | `Signal Technology Foundation`, `Signal Messenger, LLC`, `signalfoundation.org` ↔ `signal.org` | Exact (4 files; skipped `selectors`, `media`, `pivot-and-workflows`) | **Pass (3/3 questions)** — caught ProPublica API 1-year lag, extracted `A1` TY2025 IRS Form 990 XML directly via HTTP `Range`, exposed sole-member control (`Brian Acton`), Officer vs. public title discrepancy, `$105M` promissory note, and exact `A2 ↔ A2` vs. absent `A1` cross-domain tie | Delaware ICIS CAPTCHA, CA SOS `429`, CA AG DNS error, IRS TEOS API reset, ProPublica `download-xml` `403`, `crt.sh` `502`, `support.signal.org` `403` |

---

## 2. Concrete Defects & Friction Caught in Live Runs (and Fixes Applied)

Every refinement from `v0.1.0` → `v0.2.0` came directly from observed agent behavior rather than theoretical speculation:

### Defects Caught in `v0.1.0` (Evals 1–3) → Fixed in `v0.2.0`
1. **Broken internal Markdown heading anchors in `SKILL.md` (Caught in Eval 2):**
   - `SKILL.md` linked to `#access-wall-and-dead-end-fallback-ladder` and `#entity-resolution-framework`, omitting the numbered heading prefixes (`#6-...`, `#4-...`).
   - **Fix:** Repaired both anchors and ran an automated GitHub-slug anchor verifier across every Markdown file (`0` errors).
2. **AI-synthesized search summary hallucinations (Caught in Eval 2, re-confirmed in Eval 4):**
   - `search_web` summaries twice stated false live facts (claiming `@Gralhix` was active on X and `github.com/gralhix` hosted exercises; later in Eval 4 claiming Signal control rested solely with the Board).
   - **Fix:** Added an explicit rule under `A4` in `epistemics-and-verification.md` forbidding reliance on LLM-synthesized search summaries for live status, exact URL ownership, or absence without `A1`/`A2` verification.
3. **Authority tier edge cases (`A1` vs. `A4` mirrors, archived primary pages, OSM/Wikimedia) (Caught across Evals 1–3):**
   - **Fix:** Clarified official RIR/registry APIs (`A1`) vs. reputable secondary mirrors (`A4 (mirroring A1)`), archived primary sources (`A3 (of A1/A2)`), and geometric/visual alignment checks (`Derived`) against community maps/photos.
4. **Entity Resolution sub-strengths & unidirectional directionality (Caught in Evals 1–2):**
   - **Fix:** Split Tier 1 into `Strong Technical / Cryptographic (A1)` vs. `Strong Bidirectional Editorial (A2 ↔ A2)` + archive-corroborated hybrids (`A2` live outbound + recent `A3` reciprocal when live return is WAF-blocked), and distinguished *Origin-to-Platform* vs. *Platform-to-Origin* unidirectional claims.
5. **Soft vs. Hard Authwalls & Passive Open APIs (Caught in Eval 2):**
   - **Fix:** Distinguished soft authwalls (single passive unauthenticated GET exposing `<meta>`/JSON-LD/`t.co` expansion → `Partial / Blocked beyond preview`) from hard authwalls (`Blocked`), and documented passive open APIs (Bluesky AppView, Mastodon API + `rel="me"`, GitHub/GitLab APIs, WordPress `/wp-json/wp/v2/`, Wayback CDX).
6. **Infrastructure & Media operational traps observed in the wild (Caught in Evals 1–3):**
   - Added `CAA`, `DS`/DNSSEC, `_atproto`, CSP-Report-Only `report-uri`, CT aggregator lag/wildcard blind spots (`crt.sh` 502 → CertSpotter + direct TLS), and edge TCP connection-close (`≠ confirmed 404`) to `infrastructure.md`.
   - Added **occlusion/parallax false-negative guard** for chronolocation, high-confidence multi-tier graphic template matching for blurred text, and operational API fallbacks (Overpass → OSM v0.6 bbox + Nominatim; Wayback CDX → Availability API; YouTube HTML → oEmbed + thumbnails) to `media-and-location.md`.
   - Replaced real active brand examples (`bellingcat`, `gralhix`) in `selectors-and-people.md` with generic synthetic handles (`acme_sec`, `nora_osint`).
7. **Routing & report-template ergonomics (Caught in Evals 1–3):**
   - Clarified when to skip `pivot-and-workflows.md` and `infrastructure.md` for lightweight checks; added optional Entity Resolution Matrix, Blocker/Fallback Matrix, and ledger grouping tips to `report-template.md`.

### Final Micro-Refinements Caught in `v0.2.0` (Eval 4) → Applied
1. **Added 5th Entity Resolution Verdict:** `Confirmed Related Entities (Parent / Subsidiary / Same Ecosystem)` in `epistemics-and-verification.md` so legally distinct vehicles (separate EINs or isolated domains) owned/operated by one group are not forced into a binary Same vs. Distinct choice.
2. **Refined `A1` caveat:** Distinguished *agency/protocol determinations* (e.g., RIR allocations, IRS tax-exempt status) from *filer-submitted statutory declarations* hosted by an `A1` registry (e.g., Form 990 narratives, WHOIS registrant text).
3. **Added Thin vs. Registrar RDAP pointer:** Instructed following `rel="related"` registrar RDAP links in `infrastructure.md` Step 1 when TLD registry RDAP omits registrant/contact blocks.
4. **Tightened `pivot-and-workflows.md` skip rule:** Clarified skipping it when the user already supplied fixed questions rather than open-ended multi-hop exploration.

---

## 3. Validation Verdict & Known Boundaries

- **Skeleton Status:** **Validated (`v0.2.0`).** Progressive disclosure, epistemic rigor, entity resolution, lawful fallback pivoting, and focus-agnosticism held across all 4 live tests—including a blind visual geolocation/chronolocation/URL-pivot challenge and an uncovered corporate-filings domain.
- **Total Skill Footprint:** `1,072` lines across 8 compact files (`SKILL.md` is `142` lines), zero broken links or anchors, zero runtime/CLI dependencies required.
- **Confirmed Phase 2 Priority:** Eval 4 demonstrated that while the core epistemic spine handles corporate/nonprofit investigations cleanly without breaking, adding **`references/organizations.md`** next (covering public bulk feeds like IRS EO BMF / TEOS XML, Form 990 governance sections, UK Companies House, SEC EDGAR, and state-registry fallback patterns) is the highest-leverage next family module.
