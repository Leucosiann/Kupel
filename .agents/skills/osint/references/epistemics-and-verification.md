# Epistemics, Verification, Entity Resolution, and Fallbacks

Read this reference when resolving ambiguous identities, grading conflicting
sources, formulating bounded negative findings, or pivoting past access walls.

---

## 1. Epistemic Classification

Keep these four categories strictly separate in working notes and final output:

| Label | Definition | Valid Example | Invalid Overstatement (Avoid) |
| :--- | :--- | :--- | :--- |
| **Observed** | Verbatim fact read directly from a retrieved source or protocol response | "`example.org` returned `MX 10 mail.protonmail.ch` via DNS lookup `[E1]`" | "The company uses Proton exclusively for internal comms" |
| **Derived** | Deterministic decoding, parsing, or calculation from an Observed record | "EXIF `GPSLatitude` decodes to `41.0082, 28.9784` `[E2]`" | "The photo was definitely taken by the uploader at that spot" |
| **Inferred** | Analytical conclusion correlating multiple records or domain patterns | "GitHub account X and domain Y likely share an operator based on matching custom email + bidirectional bio link `[E3][E4]`" | "GitHub account X is confirmed owned by person Z" (without verifying Z) |
| **Unknown** | Fact not established due to access block, truncation, ambiguity, or lack of data | "Current registrant identity is `Unknown` (RDAP redacted for privacy `[E5]`)" | "Domain has no corporate owner" |

---

## 2. Source Authority Scale (`A1`–`A5`)

Tag every logged evidence item `[E#]` with its authority tier and UTC date:

- **`A1` — Authoritative Protocol or Official Registry**
  - Authoritative DNS answers, RDAP/WHOIS registry records, official RIR query APIs (ARIN/RIPEstat/APNIC), Certificate Transparency (CT) logs, government business/court/sanctions registries (e.g., SEC EDGAR, UK Companies House), signed cryptographic proofs.
  - *Caveat:* Distinguish *agency/protocol determinations* (e.g., RIR allocations, DNS answers, IRS tax-exempt status) from *filer-submitted statutory declarations* hosted by an `A1` registry (e.g., Form 990 narratives, WHOIS registrant text, self-signed cert fields), which reflect what was formally filed rather than independent verification of every factual detail.
- **`A2` — Primary First-Party Source**
  - Target's official website, `security.txt`, official GitHub/GitLab org, primary verified social profile, original unedited file/media published by its creator. When an issuer's official investor portal mirrors regulated filings (e.g., LSE RNS feeds or digital twins of `A1`-filed annual reports), denote `A2 (mirroring A1)`.
  - *Caveat:* Self-published claims represent what the actor *claims*, not necessarily external truth.
- **`A3` — Preserved Historical Snapshot**
  - Wayback Machine, archive.today, historical DNS/CT snapshots, preserved official documents. When an archive preserves a primary/official source, denote it `A3 (of A1/A2)` to keep both archival age and original provenance clear.
  - *Caveat:* Proves state *at the capture timestamp*, never current live state.
- **`A4` — Secondary Source / Aggregator / Established Reporting**
  - Search engine snippets, Wikipedia, reputable journalism, passive aggregators (Shodan/Censys summaries, OpenStreetMap, data brokers), and reputable secondary mirrors of official registries (e.g., ProPublica Nonprofit Explorer mirroring IRS filings — denote `A4 (mirroring A1)`).
  - *AI-synthesized search summary rule:* Never cite LLM-synthesized search answers as proof of live account status, exact URL ownership, or absence without verifying the primary `A1`/`A2` source directly; summaries routinely conflate handles or serve stale state.
  - *Caveat:* Aggregators can be stale, mis-indexed, or mis-correlated. Verify critical facts back to `A1`/`A2` whenever possible.
- **`A5` — Unverified / User-Generated / Repost**
  - Anonymous forum posts, unattributed social reposts, unverified captions, community-uploaded reference photos (e.g., Wikimedia Commons), raw paste dumps without provenance.
  - *Caveat:* Treat claims as a **lead to investigate**, never as standalone proof. *(Note: When a user-uploaded reference photo or OSM geometry is visually/trigonometrically matched against a primary target image, the geometric alignment itself is a `Derived` corroborating check, not blind trust in the caption.)*

### Circular Reporting (Citogenesis) Rule
Five websites repeating the same unverified claim count as **one** source (`A5`), not five independent corroborations. Always trace a claim upstream to its earliest observable origin before counting it as independent confirmation.

---

## 3. Coverage and Negative Claims

Record the coverage status of every major check:

- **`Complete (within scope)`:** The exact finite source was read without truncation (e.g., exact DNS TXT record set on a single queried apex domain).
- **`Partial`:** Paginated, rate-capped, sampled, or time-bounded results (e.g., top 20 search hits, first 100 CT entries).
- **`Blocked`:** Prevented by login wall, paywall, CAPTCHA, geo-restriction, rate limit, or network failure.
- **`Not Checked`:** Intentionally excluded or out of scope.

### Rules for Negative Findings
- **Never claim global absence from open-source search.**
- Only state **bounded negative observations**: name the exact source, exact query/selector, UTC date, and coverage.
  - *Good:* "No `DMARC` TXT record observed at `_dmarc.example.org` via DNS lookup on 2026-11-28 (`Complete` for that exact record lookup `[E3]`)."
  - *Bad:* "The organization has no email security controls."
  - *Good:* "No indexed mention of handle `jdoe_91` found in top 30 web search hits (`Partial` coverage `[E4]`); absence on unindexed or gated platforms remains `Unknown`."

---

## 4. Entity Resolution Framework

OSINT's highest-severity error is **false conflation** (merging two distinct people, companies, or infrastructures into one). Apply this 3-tier tie model before linking two records `X` and `Y`:

### Tie Strength Tiers
1. **Strong Technical, Registry, or Bidirectional Anchor**
   - **Strong Technical / Cryptographic (`A1` — domain/account level):** Shared unique cryptographic or protocol-verified control (PGP fingerprint, DNS TXT domain verification such as `_atproto` or GitHub `is_verified: true`, verified `rel="me"`).
   - **Strong Official Registry (`A1` — entity level):** Official corporate, charity, tax, or regulatory filing explicitly linking entities via unique registration IDs (keep entity-level `A1` ties distinct from domain-level `A1` technical ties).
   - **Strong Bidirectional Editorial (`A2` ↔ `A2`):** Explicit reciprocal links on primary surfaces (`Site A` links to `Profile B` AND `Profile B` links back to `Site A`). Note the absence of `A1` technical verification when relevant.
   - *Archive-corroborated hybrid:* A live `A2` outbound link paired with a recent `A3` archived reciprocal link (when the live return page is `Blocked` by WAF/403) qualifies as **Confirmed (archive-corroborated as of capture date)** provided no contradictions exist.
2. **Corroborated Multi-Anchor Tie**
   - At least **two independent non-trivial overlaps** across different dimensions (e.g., distinctive low-collision handle + matching unique avatar/photo + overlapping rare niche/location/timeline + consistent writing/commit metadata), with **zero unexplained contradictions**.
3. **Weak / Collision-Prone Signal (NEVER sufficient alone)**
   - Same personal name or common handle (e.g., `alex_dev`, `m_yilmaz`).
   - Same city, employer, or generic interest.
   - Shared CDN/cloud IP (Cloudflare, AWS, Fastly, GitHub Pages) or shared PaaS/web hosting.
   - **Unidirectional claims — distinguish direction:**
     - *Platform-to-Origin* (Profile B claims to be Person/Site A, without A linking back): classic impersonation risk → **Weak** (`Unresolved / Candidate`).
     - *Origin-to-Platform* (Official `A2` Site A claims handle B on a gated platform that cannot be verified passively, e.g., Discord): lower impersonation risk, yet target-side ownership remains unverified → **Unresolved / Claimed by Origin** (do not mark `Confirmed` without reciprocal observation).

### Entity Resolution Verdicts
- **Confirmed Same Entity:** Supported by ≥1 *Strong Technical/Bidirectional Anchor* (`A1`/`A2`) and checked for contradictions.
- **Confirmed Related Entities (Parent / Subsidiary / Same Ecosystem):** Legally or technically distinct entities (e.g., separate EINs/incorporations or isolated domains) verified via `A1`/`A2` anchors to belong to the same ownership or operational group.
- **Probable Same Entity:** Supported by *Corroborated Multi-Anchor Tie* (≥2 independent dimensions) with explicit reasoning and no unresolved contradictions.
- **Unresolved / Candidate:** Only *Weak* signals or conflicting facts exist. Keep entities **separate** in the report and list the tie in `Unknowns`.
- **Confirmed Distinct Entities:** Direct contradicting evidence (incompatible verified timelines, distinct authoritative IDs, explicit official disavowal).

---

## 5. Handling Contradictions

When `[E2]` conflicts with `[E5]`:
1. **Do not silently pick one.** Display both records side by side.
2. **Check timestamps first.** Many "contradictions" are simply temporal evolution (old job, migrated host, edited bio).
3. **Check authority tier.** Prefer `A1`/`A2` over `A4`/`A5`, while noting why the lower-tier source may be stale or mistaken.
4. **Check scope/entity collision.** Ask whether `[E2]` and `[E5]` actually describe two different entities sharing a name or domain history.
5. **If unresolved, log as an explicit Contradiction** in the Unknowns section.

---

## 6. Access-Wall and Dead-End Fallback Ladder

When a primary collection path is blocked or yields nothing, **never bypass access controls**. Log the blocker (`Blocked` or `Bounded Negative`) and step down the matching passive fallback ladder:

| Blocker Encountered | Passive, Lawful Fallback Pivots |
| :--- | :--- |
| **Login wall / gated social platform** (X, Instagram, LinkedIn, Facebook, TikTok) | 1. Distinguish **soft authwalls** (single passive unauthenticated GET exposing public `<meta>`, JSON-LD, or shortlinks such as `t.co` expandable via non-following `GET` → `Partial / Blocked beyond preview`) from **hard authwalls** (opaque login shell → `Blocked`).<br>2. Query search engines with exact `site:` + handle/name/quoted bio fragments (verify any AI summary against primary sources!).<br>3. Check Wayback Machine / archive snapshots of the public profile URL.<br>4. Pivot to ungated surfaces & open APIs: personal domain, GitHub/GitLab, YouTube, Mastodon/Bluesky APIs, podcast/conference/company bio pages, news quotes. |
| **Paywall or paid API gate** (paid threat intel, corporate databases, news paywalls) | 1. Check authoritative free primary registries (`A1`: RDAP, crt.sh, SEC/EDGAR, national open company portals, OpenCorporates summaries, court dockets).<br>2. Search open press releases, annual reports (PDFs), official blog posts, or secondary open summaries citing the same filing.<br>3. Log the gated source as `Blocked (paywall)` so the user knows what a paid check could add. |
| **404 / Deleted page, repo, or post** | 1. Query Wayback Machine (and CDX index for historical URLs under the path) and other public web archives.<br>2. Search exact URL or distinctive phrase in quotes across search engines for caches, mirrors, forks, or quoting articles.<br>3. Check CT logs / DNS history / package registries for residual metadata. |
| **WHOIS / RDAP privacy redaction** | 1. Pivot to Certificate Transparency logs (`crt.sh`) for subdomains and org fields.<br>2. Inspect DNS `MX`, `TXT` (SPF, DMARC, domain-verification tokens for Google/MS/GitHub/Atlassian), `NS`, and `SOA` email/host.<br>3. Inspect live/archived HTML for legal notices, privacy policy entity names, `security.txt`, `humans.txt`, favicons, analytics/verification IDs, and linked social/repo accounts.<br>4. Check historical Wayback snapshots of the domain for pre-redaction ownership clues. |
| **CDN / Reverse-Proxy / Shared Hosting IP** (Cloudflare, Akamai, Fastly, AWS CloudFront) | 1. Do **not** attribute other domains on that IP to the target.<br>2. Look for origin-adjacent infrastructure via `MX`/SPF IP ranges, non-proxied subdomains from CT logs (`mail.`, `vpn.`, `dev.`, `staging.`), `SOA` nameservers, or historical DNS records.<br>3. Pivot on content-level unique identifiers (analytics IDs, custom cert SANs, shared legal entity names, code repo links) instead of the CDN IP. |
| **Rate limit / CAPTCHA / Bot protection** | 1. Stop immediately — do not hammer or attempt to bypass.<br>2. Switch to an alternative open source/protocol answering the same question (e.g., direct DNS/RDAP instead of web wrapper; search-engine index instead of scraping target).<br>3. Record `Blocked (rate-limit/CAPTCHA)` and proceed with remaining open leads. |
| **Zero hits or noisy flooded results** | 1. Check spelling, diacritics, transliterations (e.g., Turkish `ı/i/ş/ğ/ç/ö/ü`, Cyrillic/Arabic romanizations), and format variants (`first.last`, `firstlast`, `flast`).<br>2. Strip unnecessary quotes or widen one constraint at a time.<br>3. For noisy hits, pair the seed with a high-entropy anchor (unique city, niche keyword, domain, handle fragment, year) and exclude dominant false positives (`-term`). |

---

## 7. Cognitive Bias Guardrails

Before finalizing any conclusion, run a 30-second self-audit:
- **Confirmation bias:** Did I look for evidence that *disproves* my favored hypothesis?
- **Anchoring:** Am I clinging to the user's caption or my first search hit even though later evidence weakened it?
- **Stale snapshot trap:** Am I reporting a 2021 archive or cached bio as if it is true today?
- **False precision:** Am I giving exact coordinates, dates, or attribution when the evidence only supports a city, season, or candidate pool?
