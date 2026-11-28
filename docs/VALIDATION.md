# Live Agent Validation Report

Following the evaluation discipline of [REA (`morluto/rea`)](https://github.com/morluto/rea) — *"a scripted tool sequence does not establish agent selection; that claim requires an actual agent evaluation"* — the OSINT skill skeleton and Phase 2 expansions were validated empirically using **six fresh, independent subagents** across real, lawful, publicly accessible OSINT investigations.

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
| **5** | `0.3.0` | **Phase 2 Family 1: Organizations (Non-US Multi-Entity)** (`organizations.md`) | `Raspberry Pi Foundation`, `Raspberry Pi Holdings plc`, `Raspberry Pi Ltd`, `raspberrypi.org` ↔ `raspberrypi.com` | Exact (5 files; skipped `pivot-and-workflows`, `selectors`, `media`) | **Pass (4/4 questions)** — mapped 5 GLEIF LEIs (incl. Guernsey EBT & `LAPSED` MidCo LEI), reconciled exact post-IPO shareholding (`41.28%` direct / `44.27%` concert party via Apr 2026 placing + Aug 2026 Ezrah transfer), caught cross-filing contradiction on MidCo's YE2025 holding, 3-day RNS-vs-CH director lag, TR-1 ISIN anomaly, Sept 2020/Feb 2024 trademark reversion clause, and absent `A1` cross-domain tie | UK IPO `403` CAPTCHA, USPTO TSDR reset, live `www.raspberrypi.com` Cloudflare `403`, OpenSRS `.com` `429`, IPO prospectus `422` gate, scanned image-only CH PDFs |
| **6** | `0.4.0` | **Phase 2 Family 2: Archives & Historical Continuity** (`archives-historical.md`) | `owasp.org` + legacy wiki paths (`/index.php/Main_Page`, `/index.php/OWASP_Top_Ten`, 2001–2026) | Exact (5 files; skipped `selectors`, `media`, `organizations`, `pivot-and-workflows`) | **Pass (4/4 questions)** — proved 25-year ownership continuity (`2001-09-21` RDAP → `2001-12-02` earliest capture → `2011-02-22` transfer audit), pinpointed 66h Jan 2020 MediaWiki→GitHub Pages cutover + Apr 2020 Cloudflare consolidation across 4 independent sources, uncovered unprompted Sept 2026 GitHub Pages→Vercel/Next.js migration + still-live `wiki.owasp.org` (`UA-4531126-13`), and exposed 2 live policy/license contradictions | Wayback `matchType=domain` `503` & `host` timeout, concurrent Wayback TCP refusals, Common Crawl `502`/`504` slices, GoDaddy RDAP proxy, `crt.sh` 8-week lag |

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

### Refinements Caught in `v0.3.0` (Eval 5 — `organizations.md`) → Fixed in `v0.3.1`
1. **Frontmatter drift in `SKILL.md`:** Added *"organizations and corporate/charity registries"* to `SKILL.md` frontmatter `description` so progressive-disclosure triggering covers the newly implemented family.
2. **Listed-issuer PSC exemptions & DTR 5 / TR-1 threshold blind spots (`organizations.md` Step 2):** Added explicit guidance for PSC-exempt regulated-market issuers (pivot to DTR 5 TR-1 / SEC 13D/13G, monthly TVR, Relationship Agreements, concert-party filings, and sub-3% / intra-band blind spots).
3. **Scanned image-only registry PDF fallback (`organizations.md` §5):** Added passive pivot to native digital-text twins on national charity regulators or issuer ESEF/UKSEF/investor portals when company-registry PDFs are non-searchable scans.
4. **Dual-status charitable companies & IP portal gates (`organizations.md` Steps 1 & 4):** Documented dual company+charity registration divergence checks and passive fallback from CAPTCHA/key-gated IP portals (UK IPO / USPTO TSDR) to audited statutory IP notes.
5. **Authority & Entity Resolution precision (`epistemics-and-verification.md` §2 & §4):** Added `A2 (mirroring A1)` notation for issuer investor portals hosting regulated RNS/statutory twins, and split `A1` domain/account Technical Anchors from `A1` entity-level Official Registry Anchors.

### Refinements Caught in `v0.4.0` (Eval 6 — `archives-historical.md`) → Fixed in `v0.4.1`
1. **Raw `id_` gzip payload handling (`archives-historical.md` Step 2):** Added explicit instruction to check `Content-Encoding: gzip` / `\x1f\x8b` and decompress raw `id_` responses (or pass `curl --compressed`) so raw bytes are never misread as empty HTML.
2. **`X-Archive-Orig-*` & `Memento-Datetime` forensic headers (`archives-historical.md` Step 2):** Instructed logging original archived response headers (`X-Archive-Orig-Server`, `CF-Ray`, `X-GitHub-Request-Id`, `Content-Security-Policy`) as first-class platform-migration evidence.
3. **`warc/revisit` handling in CDX (`archives-historical.md` Step 1):** Added `filter=!mimetype:warc/revisit` guidance so revisit rows (`statuscode=-`) do not mask status-code transitions under `collapse=timestamp:6`.
4. **Wayback `id_` redirect replay trap (`archives-historical.md` Step 2):** Warned to disable auto-redirect on `3xx` checks and separate Wayback `302` timestamp-resolution hops from origin `X-Archive-Orig-Location` headers.
5. **Sequential Wayback pacing & Common Crawl slice fallback (`archives-historical.md` §5):** Documented ~1–2s sequential pacing to prevent Wayback concurrent TCP refusals and retrying adjacent `CC-MAIN-*` crawl IDs on `502`/`504`.
6. **Routing clarity (`SKILL.md`):** Clarified skipping `organizations.md` when only comparing first-party web legal footers without statutory registry queries.

---

## 3. Validation Verdict & Known Boundaries

- **Skill Status:** **Validated (`v0.4.1`).** Progressive disclosure, epistemic rigor, entity resolution, lawful fallback pivoting, focus-agnosticism, and the first two Phase 2 families (`organizations.md`, `archives-historical.md`) held across all **6 live evaluations**.
- **Remaining Phase 2 Families:** `financial-crypto`, `transport-telemetry`, and `regional-registries` remain planned on the roadmap in [ARCHITECTURE.md](ARCHITECTURE.md), ready to plug in via [module-template.md](../.agents/skills/osint/resources/module-template.md).
