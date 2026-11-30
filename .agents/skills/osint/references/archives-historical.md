# Archives and Historical Data Module (Archetype: Hybrid — Structural / Provenance)

Load this module when the seed or pivot involves web archives, deleted or
quietly edited pages, Wayback Machine / CDX queries, historical domain or
profile continuity, cached snapshots, or reconstructing state across multiple
timestamps (`T1` vs. `T2`).

> **Core Epistemic Rule:** An archive capture (`A3`, or `A3 (of A1/A2)` when
> preserving an authoritative/primary page) establishes state **only at its
> capture timestamp**, never earlier publication date and never current live
> state.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Dead/404 URL, quietly edited article/policy/bio, historical
domain name, Wayback/archive.today link, old subdomain/path, pre-redaction
ownership question, or "what changed between `T1` and `T2`?"

**Core questions answered:**
- What did a URL, page, legal footer, or profile actually contain at timestamp `T1` (before deletion, edit, or WAF block)?
- When did specific content, redirects, ownership notices, or tracking IDs appear, change, or disappear?
- Was domain or account ownership **continuous** across `T1 → T2`, or did an expiration, drop/re-registration, or takeover occur?
- Which missing captures reflect real non-existence vs. crawl gaps, robots/DMCA exclusions, or archived Soft-404s?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Inventory Capture Timeline Summary-First (`A3`)
Before downloading raw HTML snapshots, map the capture distribution cheaply:
- **Wayback Machine CDX API** (`web.archive.org/cdx/search/cdx`):
  - Bound scope with `matchType=exact|prefix|host|domain`, `from=YYYYMMDD`,
    `to=YYYYMMDD`, `filter=statuscode:200` (or inspect `3xx`/`4xx` separately
    to detect redirect/deletion dates), and `fl=timestamp,original,statuscode,mimetype,digest,length`.
  - **Deduplicate unchanged captures & handle revisits:** Use `collapse=digest`
    (exact content hash changes) or `collapse=timestamp:6` (monthly sampling) to
    pinpoint **exact edit boundaries**. Add `filter=!mimetype:warc/revisit` when
    tracking status-code transitions (`warc/revisit` rows report `statuscode=-`
    and can mask whether the capture was `200` or `301`).
  - **Summary-first rule:** On high-volume sites, inspect capture counts, date
    span, status-code transitions, and unique `digest` transitions before
    fetching full snapshots.
- **Secondary independent archives:** Cross-check **Common Crawl CDX Index**
  (`index.commoncrawl.org`), **Memento TimeMaps**, **archive.today /
  archive.ph**, **Ghostarchive**, **Perma.cc**, and national web archives
  (e.g., UK Web Archive, Library of Congress) when Wayback lacks coverage or
  throttles.

### Step 2 — Retrieve Unmodified Raw Content (`A3 (of A2)`)
- **Prefer raw replay (`id_` modifier) & inspect `X-Archive-Orig-*` headers:**
  In Wayback Machine, fetch
  `https://web.archive.org/web/<YYYYMMDDhhmmss>id_/<original_url>` instead of
  the default toolbar URL. The `id_` flag returns unmodified archived bytes
  without Wayback's banner injection or rewritten outbound HTML links.
  - **Decompress raw gzip payloads (HTML *and* PDFs):** Wayback `id_` frequently
    serves raw `gzip`-compressed bytes (`Content-Encoding: gzip`, magic
    `\x1f\x8b`) for both HTML pages and archived binary files like PDFs; use
    `curl --compressed` or `gzip.decompress()` before passing bytes to HTML
    parsers or `pypdf`.
  - **Capture `X-Archive-Orig-*` headers:** Log `X-Archive-Orig-Server`,
    `X-Archive-Orig-X-Powered-By`, `X-Archive-Orig-Via`, `X-Archive-Orig-CF-Ray`,
    `X-Archive-Orig-X-GitHub-Request-Id`, `X-Archive-Orig-Content-Security-Policy`,
    and `Memento-Datetime` — these are primary infrastructure-migration proofs.
- **Check exact redirect chains (disable auto-redirect):** Inspect `301`/`302`
  captures separately with auto-redirects disabled. Even with `id_`, Wayback
  rewrites `Location:` to `/web/<ts>id_/<target>` and inserts `302` timestamp-
  resolution hops; distinguish Wayback's `302` lookup hops from origin redirect
  headers (`X-Archive-Orig-Location`). A shift from `200` to `301` or parked
  HTML often marks a migration, rebrand, or sale.
- **Preserve capture provenance:** Always log the exact archive URL, verbatim
  `original` URL (HTTP vs. HTTPS, apex vs. `www`, trailing slash/query), HTTP
  status code, and capture UTC timestamp.

### Step 3 — Diff Comparable Dimensions & Test Continuity (`T1` vs. `T2`)
- **Compare like-for-like only:** Never treat a missing sidebar, dynamic JS
  section, or broken embedded image in an archived capture as proof that
  content was absent at `T1`.
- **Check ownership/identity continuity across eras:**
  1. Compare RDAP/WHOIS creation date ([infrastructure.md](infrastructure.md))
     against the earliest Wayback capture: snapshots *earlier* than the current
     registration date indicate a **prior unrelated registrant** (expired and
     re-registered domain), not the current owner!
  2. Look for continuity anchors across captures: legal entity/company number,
     trademark/copyright holder, analytics/verification IDs, canonical branding,
     outbound social/repo links, and registrar/NS stability.
  3. Inspect `404`/parked/registrar-placeholder gaps between eras (e.g.,
     GoDaddy/Sedo/Dan parked pages) — these are primary discontinuity markers.

### Step 4 — Corroborate Beyond Web HTML (`A1` / `A3`)
When HTML archives are sparse, incomplete, or excluded:
- **Certificate Transparency (CT) timelines** ([infrastructure.md](infrastructure.md)):
  `not_before`/`not_after` history reveals when subdomains and services
  existed even if no web crawler ever archived them.
- **Git/package & public registry history:** Commit logs, release tags,
  Wayback-archived sitemaps/RSS feeds, and historical statutory filings
  ([organizations.md](organizations.md)) establish independent date bounds.
- **Live-vs.-archived boundary check:** Always verify current live state
  separately (`A1`/`A2`) before commenting on whether an archived fact still
  holds today.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `archives-historical` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Pre-redaction WHOIS/legal footer, old subdomain, old analytics ID, prior redirect target | Live DNS/RDAP/CT check, sister-domain attribution | [infrastructure.md](infrastructure.md) |
| Deleted bio, prior handle, old outbound social link, removed author byline | Cross-platform identity resolution & continuity | [selectors-and-people.md](selectors-and-people.md) |
| Archived legal entity name, company number, old registered address | Corporate/charity registry & dormancy/lineage check | [organizations.md](organizations.md) |
| Archived original poster, high-res image, or deleted PDF | Provenance, EXIF/PDF metadata, geolocation/chronolocation | [media-and-location.md](media-and-location.md) |
| Multi-timestamp content/entity deltas | Structured historical diff report (`compare-over-time`) | [pivot-and-workflows.md](pivot-and-workflows.md) |

---

## 4. Common Traps and False Positives

- **Capture Timestamp ≠ Publication Date:** A page first archived on
  `2019-05-09` establishes an **upper bound** (existed on or before that date),
  not when it was written or last edited.
- **Wayback Rewritten Links & Injected Scripts:** Default Wayback replay
  rewrites links to `/web/<ts>/...` and injects archive JS; always inspect
  `id_` raw replay before attributing scripts, headers, or exact URLs to the
  origin site.
- **Soft-404 & Parked Pages Archived as `HTTP 200`:** Filtering CDX by
  `statuscode:200` does not guarantee genuine site content — parked pages,
  custom 404 templates, Cloudflare challenge pages, and expired-domain spam
  routinely archive as `200 OK`. Inspect payload length and HTML body.
- **Broken SPA / JS-Rendered Captures:** Client-side apps (React/Next/Vue)
  frequently archive as blank shells when API calls fail in replay; inspect
  embedded JSON (`__NEXT_DATA__`, JSON-LD, `<meta>`, inline `<script>`) in
  raw `id_` HTML before concluding content is missing.
- **Exclusion ≠ Non-Existence:** Zero Wayback hits can result from historical
  `robots.txt` blocks, owner takedown/exclusion requests, non-indexed paths,
  or crawl gaps — never treat `0` CDX hits as proof a URL never existed.
- **Cross-Era Attribution Trap:** Attributing pre-drop archived content (from
  before a domain's current RDAP creation date) to the current domain owner.
- **Exact URL Normalization Misses:** Searching only `https://example.org/page`
  misses captures archived under `http://www.example.org:80/page/` or mixed
  case/query parameters; query CDX at `prefix` or `host` scope first.

---

## 5. Access-Wall and Dead-End Fallbacks

- **Wayback CDX / replay returns `503`, `429`, timeouts, or TCP connection refusals:**
  1. **Pace requests sequentially** (~1–2s spacing) — concurrent bursts against
     `web.archive.org` frequently trigger immediate TCP connection refusals.
  2. Narrow the query (`from`/`to` year range, `limit`, `collapse=timestamp:6`,
     exact URL instead of wide wildcard `domain` match).
  3. Fall back to the lightweight Wayback Availability API
     (`https://archive.org/wayback/available?url=...&timestamp=YYYYMMDD`).
  4. Pivot to **Common Crawl CDX Index** (`index.commoncrawl.org/collinfo.json`
     — if one slice returns `502`/`504`, try adjacent `CC-MAIN-*` crawl IDs),
     Memento TimeMaps, or open search-engine quotes of distinctive text/URLs.
- **Wayback returns `403` / URL excluded from archive:**
  - Log as `Blocked (archive exclusion)`. Pivot to Common Crawl, archive.today,
    Perma.cc, national web archives, third-party quoting articles/RSS mirrors,
    or CT/DNS/filing histories.
- **Single snapshot is a broken SPA shell or truncated capture:**
  - Check adjacent timestamps (`±1–3` captures), inspect raw `id_` inline JSON
    / `<meta>` tags, or look for archived `/sitemap.xml`, `/rss.xml`, or
    `/wp-json/` endpoints from the same period.

---

## 6. Verification Checklist

Before finalizing archival or historical findings:
- [ ] Did I use raw unmodified replay (`id_`) or verify that archive rewriting did not distort cited URLs, headers, or scripts?
- [ ] Is every archived finding tagged `A3` (or `A3 (of A1/A2)`) with exact capture UTC timestamp and separated from current live state?
- [ ] Did I check domain registration/transfer dates and parked-page gaps to verify ownership continuity across eras?
- [ ] Are `0` archive hits, exclusions, timeouts, or broken JS captures logged as `Bounded Negative`/`Blocked`/`Partial` rather than proof of historical absence?
- [ ] Did I treat the earliest capture date as an **upper bound** on existence rather than the exact publication date?

---

## 7. Open Sources, APIs, and Tools Toolbox

Direct archival APIs, URL replay modifiers, and historical corroboration feeds:

| Capability | Direct Endpoint / Pattern | Auth / Notes |
| :--- | :--- | :--- |
| **Wayback Machine CDX Index** | `https://web.archive.org/cdx/search/cdx?url=<url>&output=json&fl=timestamp,original,statuscode,mimetype,digest,length&filter=!mimetype:warc/revisit&collapse=digest` | Key-free JSON (`A3`); add `matchType=exact\|prefix\|host\|domain`, `from=YYYYMMDD`, `to=YYYYMMDD`, `limit=N`; pace ~1–2s sequentially |
| **Wayback Availability Check** | `https://archive.org/wayback/available?url=<url>&timestamp=YYYYMMDD` | Key-free JSON (`A3`); fast fallback when CDX returns `503` |
| **Wayback Replay Modifiers** | `https://web.archive.org/web/<ts><flag>/<url>`<br>Flags: `id_` (raw unmodified bytes — **preferred**), `if_` (iframe/no toolbar), `im_` (image), `js_` (script), `cs_` (stylesheet) | Key-free (`A3`); pass `curl --compressed` (or check `\x1f\x8b` gzip) and inspect `X-Archive-Orig-*` headers |
| **Common Crawl Index & WARC** | Crawl list: `https://index.commoncrawl.org/collinfo.json`<br>Query slice: `https://index.commoncrawl.org/<CC-MAIN-ID>-index?url=<url>&output=json`<br>Raw bytes: HTTP `Range: bytes=<offset>-<offset+length-1>` against `https://data.commoncrawl.org/<filename>` (gzip WARC record) | Key-free (`A3`); retry adjacent `CC-MAIN-*` slices on transient `502`/`504` |
| **URLScan Scan Summaries** | `https://urlscan.io/api/v1/search/?q=page.domain:<domain>` | Key-free JSON (`A4`): ~30-day scan summaries (IPs, ASNs, titles, screenshots); `/result/<uuid>/` needs API key (`403` unauth) |
| **Secondary Web Archives** | `https://archive.today/<url>` (or `archive.ph` / `archive.is`), `https://ghostarchive.org/search?term=<url>`, `https://perma.cc`, UK Web Archive, Library of Congress Web Archives | Useful when Wayback has `robots.txt`/owner exclusions (some require browser due to CAPTCHA) |
| **Deleted Public Code Archives** | Software Heritage (`https://archive.softwareheritage.org` — web browse or token-authenticated `/api/1/origin/...`; anonymous API may serve bot challenge), GitHub/GitLab forks & commit history | Recovers deleted repositories and historical `CNAME`/config commits |

**Local CLI tools to leverage when installed:**
- `curl -sS --compressed -D -` (capturing `X-Archive-Orig-*` headers + decompressed `id_` HTML without following redirects when auditing `3xx`), `waybackurls`, `gau`, Python `gzip`/`zlib` for raw `id_` and Common Crawl WARC byte-range decoding.
