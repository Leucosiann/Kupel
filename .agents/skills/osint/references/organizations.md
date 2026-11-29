# Organizations Module (Archetype: Hybrid — Structural / Identity)

Load this module when the seed or pivot involves legal entities, companies,
nonprofits/charities, corporate registries, beneficial ownership, governance,
officers/directors, parent–subsidiary structures, trademarks/patents, public
procurement, or sanctions/regulatory filings.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Legal entity name, brand/trading name (DBA), company or
charity registration number, tax/entity ID (EIN, VAT, LEI, CIK, CRN, KvK,
RSIN), legal/imprint page, officer/director name + org context, trademark or
grant record.

**Core questions answered:**
- What is the exact legal identity, jurisdiction, registration ID, and current status (Active / Dormant / Dissolved)?
- Who owns, governs, or controls the organization (parent/subsidiaries, disregarded entities, PSC/UBO, sole-member bylaws, board vs. officers)?
- How are legal roles split across related entities (contracting party, IP/trademark holder, fundraising charity, operating subsidiary)?
- What do authoritative filings establish about leadership, finances, or compliance, and what is lagged or undisclosed?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Anchor Exact Legal Identity & Jurisdiction (`A1`)
- **Separate brand from legal entity:** Never assume a website brand equals a
  single legal corporation; record exact registered spelling, legal form
  (Ltd, plc, Inc., LLC, Stichting, GmbH, A.Ş.), domicile, and unique registry ID.
- **Query open authoritative registries (`A1`) first:**
  - *Corporate & securities:* National open company registers (e.g., UK
    Companies House, EU BRIS / national open commercial portals), securities
    regulators (e.g., US SEC EDGAR, UK RNS/FCA), and the Global Legal Entity
    Identifier Foundation (GLEIF LEI).
  - *Nonprofits & charities:* National charity registers (e.g., UK Charity
    Commission, IRS Exempt Organizations Business Master File `eo_<st>.csv` and
    TEOS XML bulk feeds, national public-benefit/ANBI registers). Note that
    dual-status charitable companies (e.g., UK company-limited-by-guarantee
    charities) appear on *both* company and charity registers, which can diverge
    slightly in trustee dates or income presentation — cross-check both.
- **Respect the `A1` caveat:** Distinguish *agency determinations* (status,
  incorporation date, tax-exempt ruling) from *filer-submitted statutory
  declarations* hosted by the agency (narrative descriptions, officer hours,
  box-declared websites).

### Step 2 — Map Ownership, Governance, and Group Structure (`A1` / `A2`)
- **Extract high-signal structural schedules (summary-first):**
  - *Corporate filings:* Parent/subsidiary lists (e.g., SEC 10-K Exhibit 21,
    annual report group/subsidiary notes), Persons with Significant Control
    (PSC) / beneficial ownership registers, share-capital & confirmation
    statements, director appointment/resignation history.
  - *Listed-issuer PSC exemptions & threshold rules:* Regulated-market listed
    companies (e.g., LSE Main Market `plc`) are typically **PSC-exempt** at
    company registries. Pivot immediately to **major-shareholding notifications
    (UK DTR 5 TR-1 / US SEC Schedule 13D/13G), monthly Total Voting Rights
    (TVR), Relationship Agreements, and Takeover Panel concert-party
    disclosures**. Account explicitly for threshold blind spots (e.g., sub-3%
    stakes or intra-percentage-band changes that trigger no TR-1).
  - *Nonprofit filings:* Governing body voting vs. independent counts, sole-
    member or special appointment powers (e.g., IRS Form 990 Part VI + Schedule
    O), officer/director/key-employee tables (Part VII), related-party loans or
    transactions (Schedule L), and disregarded/related entities (Schedule R).
- **Compare statutory titles vs. public titles:** Legal officer roles in `A1`
  filings often differ materially from marketing/executive titles on `A2`
  websites or press releases; document both when they diverge.
- **Apply multi-entity resolution:** Use `Confirmed Related Entities (Parent /
  Subsidiary / Same Ecosystem)` for legally distinct vehicles (separate
  company numbers/EINs) verified under common ownership or control.

### Step 3 — Cross-Check First-Party Disclosures (`A2`)
- Inspect `/legal`, `/terms`, `/privacy`, `/impressum`, `/about`, `/investors`,
  `/governance`, `/donate`, and `/brand/trademarks`.
- Map **which legal entity** performs each public role: user-facing contract
  counterparty, data controller, trademark owner, donation recipient, and
  domain operator.
- Inspect published annual reports, accounts, or impact PDFs (pivot to
  [media-and-location.md](media-and-location.md) if document metadata matters).

### Step 4 — Intellectual Property, Procurement, and Sanctions (`A1` / `A4`)
- **Trademarks & patents:** Query public IP registries (USPTO TSDR, UK IPO,
  EUIPO, WIPO Global Brand Database) to verify IP owner identity and assignment
  chains across corporate restructurings. Where IP portals enforce CAPTCHAs or
  API keys (e.g., UK IPO `403`, unauthenticated USPTO TSDR resets), log as
  `Blocked` and pivot to audited statutory IP/related-party notes (`A1`/`A2`)
  and brand/trademark rules pages (`A2`/`A3`).
- **Public contracts & grants:** Check open procurement/grant portals (e.g.,
  USASpending, EU TED, national tender registers) for public-sector ties.
- **Sanctions & enforcement lists:** Check official consolidated lists (OFAC,
  EU, UN, UK OFSI) **only with multi-attribute matching** (exact entity ID,
  jurisdiction, address, aliases) — never flag on bare name similarity.

### Step 5 — Historical Lineage & Continuity (`A1` / `A3`)
- Check prior registered names, incorporation vs. dormancy/dissolution dates,
  mergers/spin-outs, and archived legal footers (Wayback Machine `A3`) to
  distinguish an active rebrand from a dormant predecessor or unrelated entity.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `organizations` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Official websites, investor portals, domain disclosures, legal emails | DNS, RDAP, CT logs, cross-domain linkage | [infrastructure.md](infrastructure.md) |
| Directors, officers, PSCs/UBOs, founders, return signatories | Public profiles, cross-directorships, bios | [selectors-and-people.md](selectors-and-people.md) |
| Headquarters/office addresses, published PDFs, facility photos | Document metadata, satellite/street geolocation | [media-and-location.md](media-and-location.md) |
| Prior legal names, entity transitions, historical footers | Continuity and change analysis over time | [archives-historical.md](archives-historical.md) / [pivot-and-workflows.md](pivot-and-workflows.md) |
| Published crypto treasury/donation wallets or OpenCollective host | On-chain balances, flows, open grant ledger | [financial-crypto.md](financial-crypto.md) |
| Corporate patents, R&D grants, clinical trials, or litigation/enforcement | Inventor/assignee families, NSF/CORDIS grants, court judgments | [academic-legal-patents.md](academic-legal-patents.md) |
| Corporate aircraft, shipping SPV, or maritime operator/manager | Tail/ICAO24, IMO/MMSI flag history & live telemetry | [transport-telemetry.md](transport-telemetry.md) |
| Non-English legal entity or local-script registry name | Native-language registry terms, Wikidata/GLEIF aliases | [multilingual-search.md](multilingual-search.md) |

---

## 4. Common Traps and False Positives

- **Brand vs. Legal Entity Conflation:** Treating a unified brand (e.g., a
  foundation and its commercial operating company) as a single legal person
  despite distinct company numbers, tax statuses, or governance.
- **Registered Agent / Virtual Office / Co-Working Address Trap:** Dozens or
  thousands of unrelated entities share a registered agent, corporate
  secretary, law firm, or mail-drop address. Shared registered-office addresses
  alone carry **zero** common-ownership proof.
- **Filing Lag & Stale Aggregator Mirrors:** Statutory/annual filings routinely
  lag 6–18 months behind current leadership or ownership changes. Secondary
  APIs/mirrors (`A4 (mirroring A1)` such as ProPublica JSON or cached corporate
  aggregators) can lag even further behind the upstream `A1` registry; always
  check the filing period end date (`tax_period` / `made_up_to`) and live `A1`
  source when currency matters.
- **Cross-Jurisdiction Name Collisions:** Unrelated companies routinely share
  identical names across states or countries. Anchor every entity by
  `Jurisdiction + Registry ID`, never bare name.
- **Sanctions / PEP Name-Only False Positives:** Flagging an entity or officer
  on name overlap without corroborating identifiers is a critical error.
- **Circular Self-Published Citations:** Multiple articles repeating a company's
  own `A2` footer registration number do not elevate that number to `A1`.

---

## 5. Access-Wall and Dead-End Fallbacks

- **State/local corporate portal blocked by CAPTCHA, `429`, or paywall:**
  1. Log the registry as `Blocked (CAPTCHA / rate-limit / paywall)`.
  2. Pivot to open `A1` national/federal filings covering the same entity
     (e.g., IRS EO BMF CSV + TEOS XML index/HTTP `Range`, SEC EDGAR, UK
     Companies House / Charity Commission, GLEIF LEI, national gazettes).
  3. Cross-check published audited annual reports (`A2`) and reputable
     secondary mirrors (`A4 (mirroring A1)` such as OpenCorporates or
     ProPublica), explicitly marking state-specific file numbers unverified.
- **Registry statutory PDFs are image-only scans (zero extractable text):**
  - Pivot passively to the native digital-text twin of the same statutory
    accounts hosted on the national charity regulator portal or the issuer's
    investor-relations / ESEF / UKSEF reporting page (`A1` or `A2 (mirroring A1)`).
- **Secondary mirror API returns `403` or lags behind the latest filing year:**
  - Switch directly to the upstream `A1` registry portal or official bulk feed.
- **Private closely-held entity with minimal statutory disclosure:**
  - Pivot via trademark/patent filings, public tenders/grants, court dockets,
    live/archived legal imprints ([infrastructure.md](infrastructure.md)), and
    mark undisclosed ownership/financials explicitly as `Unknown`.

---

## 6. Verification Checklist

Before finalizing organizational findings:
- [ ] Is every entity anchored by exact legal name, jurisdiction, and unique registry ID (not bare brand/trading name)?
- [ ] Are `A1` agency determinations, `A1` filer-submitted statutory declarations, `A4 (mirroring A1)` mirrors, and `A2` website claims clearly distinguished?
- [ ] Did I check for filing/reporting lag (period end date vs. current UTC date) and live website bio staleness?
- [ ] Did I avoid inferring common ownership solely from shared registered-agent, virtual-office, or law-firm addresses?
- [ ] Are blocked state/paid registries and non-public governance documents (bylaws, private shareholder ledgers, redacted Schedule B) recorded as `Blocked`/`Unknown`?

---

## 7. Open Sources, APIs, and Tools Toolbox

Direct authoritative registries, bulk feeds, and structured APIs for global
corporate, nonprofit, IP, procurement, and governance research:

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Global LEI & Parent Consolidation** | `https://api.gleif.org/api/v1/lei-records?filter[fulltext]=<name>`<br>`.../lei-records/<lei>/direct-parent`, `/ultimate-parent`, `/isins` | Key-free JSON (`A1`): legal status, addresses, Level 2 parent trees, ISINs |
| **US Public Companies (SEC EDGAR)** | `https://data.sec.gov/submissions/CIK<10-digit-cik>.json`<br>`https://efts.sec.gov/LATEST/search-index?q="<entity_or_phrase>"` | Key-free JSON (`A1`); **must send descriptive `User-Agent: AppName email@domain`** |
| **US Nonprofits (IRS & ProPublica)** | `https://www.irs.gov/pub/irs-soi/eo_<state_2letter>.csv` (EO BMF)<br>`https://apps.irs.gov/pub/epostcard/990/xml/<year>/index_<year>.csv` (+ HTTP `Range` from ZIP)<br>`https://projects.propublica.org/nonprofits/api/v2/search.json?q=<name>` & `/organizations/<ein>.json` | Key-free (`A1` IRS / `A4 mirroring A1` ProPublica; check ProPublica v2 API vs. HTML for 1-year lag) |
| **UK Companies & Charities** | `https://find-and-update.company-information.service.gov.uk/company/<crn>`<br>`https://register-of-charities.charitycommission.gov.uk/` | Key-free web (`A1`); Companies House REST API also free with key |
| **EU VAT Verification** | `https://ec.europa.eu/taxation_customs/vies/rest-api/ms/<country_2letter>/vat/<number>` | Key-free JSON (`A1`) |
| **Board & Influence Graphs** | `https://littlesis.org/api/entities/search?q=<name>` | Key-free JSON (`A4`): interlocks, donations, board memberships |
| **US Federal Contracts & Grants** | `https://api.usaspending.gov/api/v2/search/spending_by_award/` (**`POST`** JSON)<br>`https://api.usaspending.gov/api/v2/autocomplete/recipient/` (**`POST`** JSON) | Key-free JSON (`A1`); requires `POST` with `Content-Type: application/json` |
| **EU Public Procurement** | EU TED (`ted.europa.eu`) public search & notices | Open web / XML (`A1`) |
| **Sanctions, PEP & Court Records** | OpenSanctions (`opensanctions.org` web; `api.opensanctions.org` requires API key), OFAC SDN (`sanctionssearch.ofac.treas.gov`), EU Consolidated Sanctions, CourtListener (`courtlistener.com` web; `/api/rest/v4/` requires free token) | Match on multi-attribute IDs, never bare names |
| **Trademarks & Patents** | Google Patents (`patents.google.com`), WIPO Global Brand Database, EUIPO eSearch, UK IPO (`trademarks.ipo.gov.uk` — CAPTCHA), USPTO TSDR (API key) | Pivot to statutory accounts IP notes when portals CAPTCHA-block |

**Local tools to leverage when inspecting statutory filings:**
- Python `pypdf` / `pdfplumber` / `pdftotext` for digital PDFs, `tesseract` / OCR for image-only scanned registry PDFs, `xml.etree.ElementTree` for IRS Form 990 XMLs, and HTTP `Range` requests to extract single XMLs out of large IRS TEOS ZIP archives without downloading gigabytes.
