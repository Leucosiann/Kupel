# Breaches, Vulnerabilities, and Exposure Module (Archetype: Structural / Threat)

Load this module when the seed or pivot involves data breach history, exposed
services/ports, passive vulnerability intelligence (CVE / KEV / OSV),
ransomware leak claims, public code/secret exposure metadata, or domain/IP
threat posture.

> **Core Epistemic Rule:** Threat-actor leak sites and ransomware victim posts
> are **`A5` (unverified claims)**—never confirmed breaches until corroborated
> by `A1`/`A2` disclosures or reputable `A4` reporting. Focus strictly on
> **incident metadata** (breach name, date, exposed data classes, CVE/KEV
> status, observed open services)—never retrieve or reproduce raw leaked
> passwords or sensitive personal credentials.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Domain (`example.org`), email address, IPv4/IPv6, CIDR/ASN,
software/package name + version, CVE ID (`CVE-2021-44228`), GHSA/OSV ID,
organization name in a breach or ransomware context.

**Core questions answered:**
- Has this domain or organization been involved in documented historical data breaches (dates, scope, exposed data classes)?
- Does an email selector appear in known breach metadata catalogs (without claiming account compromise today)?
- What open ports, services, CPEs, and known vulnerabilities are passively observed on an IP or web surface?
- Is a referenced CVE actively exploited (`CISA KEV`) or affecting a verified software/package version (`OSV`)?
- Is a ransomware group's victim claim corroborated by independent primary or reputable secondary evidence?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Historical Breach Metadata (`A4` / `A2`)
- **Domain / Organization Breach History:** Query the HaveIBeenPwned public
  breach catalog (`haveibeenpwned.com/api/v3/breaches` — key-free) and filter
  by `Domain` or `Name`/`Title`. Record exact `BreachDate`, `AddedDate`,
  `PwnCount`, `DataClasses`, `IsVerified`, `IsFabricated`, `IsSpamList`,
  `IsStealerLog`, `IsMalware`, `Attribution`, and `DisclosureUrl`.
  - **Do not equate `IsVerified: true` with a first-party server breach!**
    In HIBP, `IsVerified: true` validates dataset authenticity—public API
    scrapes (e.g., Trello 2024) carry `IsVerified: true` and `IsSpamList/
    IsStealerLog/IsMalware: false` identically to server breaches. Always read
    `Description` and cross-check `A1`/`A2` disclosures (e.g., SEC Form 8-K
    Item 1.05, vendor advisories) to separate first-party server compromises
    from third-party API scrapes, combo lists, spam lists, and stealer-log
    aggregations (where a user's email appeared via malware on their own device
    rather than a server breach of that domain).
- **Email Breach Presence (Metadata Only):** Query open metadata checkers
  (e.g., `api.xposedornot.com/v1/check-email/<email>` — key-free; or HIBP
  breached-account endpoint if a user supplies an API key). Log only breach
  names and dates; note that older breaches do not prove current password
  compromise.

### Step 2 — Passive External Exposure & Web Posture (`A4` / `A1`)
- **IP Port / Service / CVE Summary:** Query `https://internetdb.shodan.io/<ip>`
  (key-free; supports both IPv4 and IPv6) for passively observed `ports`,
  `hostnames`, `cpes`, `tags`, and `vulns`.
  - **Crucial verification check:** First classify the IP via
    [infrastructure.md](infrastructure.md) (CDN/PaaS vs. dedicated origin).
    `InternetDB` omits scan timestamps (corroborate freshness externally) and
    its CVEs are **version-banner inferences (`Inferred`)** that frequently
    produce false positives from OS security backports (Debian/Ubuntu/RHEL),
    **unloaded optional server modules** (e.g., `mod_proxy_ftp`,
    `mod_vhost_alias`), or shared CDN edge IPs!
- **Web Surface & Redirect/Asset Exposure:** Query `https://urlscan.io/api/v1/search/?q=domain:<domain>`
  (key-free) for recent (~30-day) scan summary cards (`task`, `page`, `stats`,
  IPs, ASNs, titles, screenshot URLs, exposed staging hostnames). Note that
  full scan detail endpoints (`/api/v1/result/<uuid>/`, containing third-party
  script domains and full DOM links) require a free API key (`HTTP 403`
  unauthenticated).
- **Public Code & Secret Exposure Indicators:** Search public GitHub/GitLab
  repositories or `grep.app` for exposed configuration files, internal domains,
  or staging endpoints (report only file location and rule/finding class—never
  copy live credentials into reports!).

### Step 3 — Vulnerability Context & Exploitation Status (`A1` / `A2`)
- **Active Exploitation Status (`A1`):** Cross-check any CVE against the
  official **CISA Known Exploited Vulnerabilities (KEV)** JSON catalog
  (`known_exploited_vulnerabilities.json`) for `dateAdded`, `dueDate`,
  `knownRansomwareCampaignUse`, and vendor/product confirmation.
- **Official CVE Record (`A1` — General / Server / OS CVEs):** Query MITRE's
  key-free CVE Program API (`https://cveawg.mitre.org/api/cve/<CVE>`) for
  authoritative descriptions, affected vendor/product/version ranges, and
  vendor advisory references (essential for non-OSS/server CVEs such as Apache
  HTTPD or OpenSSH returned by `InternetDB`).
- **Open-Source Package Vulnerabilities (`A1`/`A2`):** Query `https://api.osv.dev/v1/vulns/<id>`
  or `POST /v1/query` (with ecosystem + package + version). Note that querying
  a `CVE-*` ID directly on `/v1/vulns/CVE-...` often returns a CPE/GIT wrapper
  with `package: null`; pivot into its `aliases` (`GHSA-*`, `PYSEC-*`,
  `RUSTSEC-*`) or use `POST /v1/query` for exact structured ecosystem/version
  ranges and fixed commits.

### Step 4 — Ransomware & Threat-Actor Claim Verification (`A5` → Corroborate)
- Query open victim-tracking aggregators (e.g., `https://api.ransomware.live/v2/recentvictims`
  or `/v2/searchvictims/<query>`) strictly as **`A5` leads**. Note that
  `/v2/searchvictims/<query>` performs broad substring matching (prefer
  distinctive domain stems over short generic words) and feed entries may
  contain AI-generated summaries or occasional country-vs.-description
  geography mismatches.
- Before elevating any ransomware claim beyond `Unverified Threat-Actor Claim`:
  1. Check first-party disclosures (`A2`): official status page, press/newsroom,
     SEC Form 8-K Item 1.05 (US public companies via [organizations.md](organizations.md)),
     or regulatory breach notices (state AG / ICO / CNIL).
  2. Check independent reputable cybersecurity reporting (`A4`).
  3. Watch for **recycled/re-extorted old breaches** and **subsidiary vs.
     parent misattribution** by threat actors inflating impact.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `breaches-and-exposure` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Exposed origin IP, staging subdomain, or leaked domain in `URLScan`/`InternetDB` | ASN/CDN verification, DNS/CT footprint | [infrastructure.md](infrastructure.md) |
| Email appearing in breach catalog or exposed git commit metadata | Selector attribution, account timeline | [selectors-and-people.md](selectors-and-people.md) |
| Ransomware claim or major breach on a public company | SEC 8-K Item 1.05 / UK RNS / regulatory filing | [organizations.md](organizations.md) |
| Historical exposed page, defacement, or removed incident notice | Archived snapshot recovery (`id_` replay) | [archives-historical.md](archives-historical.md) |

---

## 4. Common Traps and False Positives

- **Treating Threat-Actor Claims (`A5`) as Confirmed Breaches:** Ransomware
  groups routinely bluff, recycle old third-party leaks, or misname victims.
- **Backported Patch / Unloaded Module / Banner CVE False Positives:** Passive
  scanners (`InternetDB`/Shodan) map banner versions (e.g., `OpenSSH 8.9p1
  Ubuntu` or `Apache httpd`) to CVEs without seeing OS security backports or
  whether optional modules (`mod_proxy_ftp`, `mod_vhost_alias`) are actually
  loaded; treat scanner CVEs as **candidates (`Inferred`)**, not confirmed
  exploitable vulnerabilities.
- **CDN / Shared IP Attribution Error:** Reporting ports/CVEs from
  `internetdb.shodan.io` on a Cloudflare, Fastly, or shared hosting IP as
  belonging to the target organization's backend.
- **Stealer-Log / Combo-List Misinterpretation:** Seeing `company.com` inside
  a stealer-log or credential-stuffing dump does not prove `company.com`'s
  servers were breached—it often reflects infected end-user devices.
- **Stale Scan Lag:** Passive IP/web scan caches (`InternetDB`, `URLScan`) can
  reflect services decommissioned days or months ago; verify timestamps and
  live state before reporting active exposure.
- **Zero Hits ≠ Never Breached:** Absence from HIBP, XposedOrNot, or
  Ransomware.live is a bounded negative (`Partial` coverage), never proof of
  zero historical compromises.

---

## 5. Access-Wall and Dead-End Fallbacks

- **HIBP per-email endpoint requires a paid API key:** Use the key-free
  `api.xposedornot.com/v1/check-email/<email>` for metadata presence and the
  key-free HIBP `/api/v3/breaches` catalog for domain-level incidents, logging
  paid HIBP email queries as `Blocked (paid API)`.
- **`URLScan` `/result/<uuid>/` returns `HTTP 403` (or search returns empty):**
  Unauthenticated `urlscan.io/api/v1/search/` returns summary metadata only
  (~30-day window); log full DOM/third-party-script inspection as `Blocked
  (API key required)` unless a user key is supplied, and pivot to live/Wayback
  HTML (`archives-historical.md`) or `InternetDB` on resolved non-CDN IPv4/IPv6
  addresses (including `MX`/SPF IPs).
- **Ransomware claim lacks vendor confirmation:** Check regulatory breach
  portals (US state AG trackers, SEC 8-K, EU/UK DPA news) and reputable trade
  reporting (`A4`), keeping unconfirmed claims explicitly marked `A5 — Unverified`.

---

## 6. Verification Checklist

Before finalizing breach, vulnerability, or exposure findings:
- [ ] Are ransomware/leak-site posts clearly tagged `A5` unless independently corroborated by `A1`/`A2`/`A4`?
- [ ] Did I verify that `InternetDB` IPs are not shared CDN/PaaS proxies and label passive scanner CVEs as `Inferred` candidates (accounting for OS backports)?
- [ ] Did I distinguish first-party server breaches from stealer logs, combo lists, and third-party scrapes?
- [ ] Did I report only breach/exposure **metadata** without reproducing raw leaked passwords or private credentials?
- [ ] Are zero-hit queries logged as bounded negatives with exact source and UTC timestamp?

---

## 7. Open Sources, APIs, and Tools Toolbox

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Domain/Org Breach Catalog** | `https://haveibeenpwned.com/api/v3/breaches` (and `/api/v3/breach/<name>`) | Key-free JSON (`A4`): read `Description` + `IsMalware`/`IsStealerLog`/`Attribution` (not just `IsVerified`) |
| **Email Breach Metadata** | `https://api.xposedornot.com/v1/check-email/<email>` | Key-free JSON (`A4`): breach names only; verify against HIBP catalog |
| **Passive IP Ports, CPEs & CVEs** | `https://internetdb.shodan.io/<ip>` | Key-free JSON (`A4`): IPv4/IPv6 ports, hostnames, CPEs, candidate CVEs (no scan timestamp) |
| **Web Exposure & Scan Summaries** | `https://urlscan.io/api/v1/search/?q=domain:<domain>` (or `ip:<ip>`) | Key-free JSON (`A4`): ~30-day scan summaries (`task`/`page`/`stats`, screenshots); `/result/<uuid>/` needs API key (`403` unauth) |
| **Actively Exploited CVEs** | `https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json` | Key-free JSON (`A1`): official CISA KEV catalog & ransomware-use flag |
| **Official CVE Records (General)** | `https://cveawg.mitre.org/api/cve/<CVE>` | Key-free JSON (`A1`): official MITRE CVE Program affected products, versions & vendor references |
| **Package / OSS Advisories** | `https://api.osv.dev/v1/vulns/<id>` & `POST https://api.osv.dev/v1/query` | Key-free JSON (`A1`/`A2`): pivot `CVE-*` → `aliases` (`GHSA-*`/`PYSEC-*`) or `POST /v1/query` for structured package ranges |
| **Ransomware Claim Feed** | `https://api.ransomware.live/v2/recentvictims` & `/v2/searchvictims/<query>` | Key-free JSON (**`A5` lead only** — prefer domain stems; check AI-desc/geo errors & corroborate independently!) |
| **Public Code Search** | `https://grep.app`, GitHub Code Search | Open code exposure discovery |

**Local CLI tools to leverage when installed:** `curl`, `httpx`, `nuclei` *(authorized scope)*, `nmap` *(authorized active scope)*, `subfinder` (run `check_tools.py --family breaches --json`). See [local-tools.md](local-tools.md).
