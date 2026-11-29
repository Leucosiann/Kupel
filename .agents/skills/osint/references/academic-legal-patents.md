# Academic, Legal, and Patents Module (Archetype: Hybrid — Structural / Identity)

Load this module when the seed or pivot involves researchers, scholarly papers,
DOIs, ORCID/ROR institutional links, public research grants, clinical trials,
patents and inventor/assignee networks, court dockets/judgments, legislation, or
regulatory enforcement notices.

> **Core Epistemic Rule:** Distinguish **authoritative legal/registry records
> (`A1`)** (court judgments, enacted statutes, official patent grants,
> government grant awards, ROR/CrossRef/DataCite records) from **self-reported
> or secondary aggregations (`A2`/`A4`)** (ORCID profiles, arXiv preprints,
> OpenAlex author disambiguation clusters, Google Patents mirrors). Never merge
> two researchers or inventors on name overlap alone—require ORCID, shared
> institutional affiliation + domain/email, or continuous co-author/patent
> family chains.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Researcher or inventor name, ORCID (`0000-0002-...`), DOI
(`10.xxxx/...`), arXiv ID (`2303.08774`), PubMed PMID, ROR institution ID,
grant/award ID (NSF, EU Horizon/CORDIS, NCT clinical trial), patent number
(`US10000000B2`, `EP...`, `WO...`), case citation, court docket, CELEX ID, or
organization name in an R&D / IP / litigation context.

**Core questions answered:**
- Which verified publications, preprints, datasets, or clinical trials belong to a specific researcher or institution (separating homonymous authors)?
- Who funded a research line (NSF, EU Horizon/CORDIS, Europe PMC grant links), and which collaborators/institutions co-authored or co-patented together?
- Who is the **inventor** vs. **original assignee** vs. **current assignee** of a patent family, and is the patent an **application (`A1`/`A2`)** or a **granted patent (`B1`/`B2`)**?
- What authoritative judgments, statutes, or regulatory/enforcement notices exist for a person, organization, or legal issue across open court/statutory APIs?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Academic Identity, Publications & Co-Author Graph (`A1` / `A2` / `A4`)
- **Anchor Institutional & Researcher IDs First:**
  - Resolve institutions via **ROR v2** (`api.ror.org/v2/organizations?query=<name>` — `A1`) for canonical ROR ID, official domains, aliases, and parent/child research entities.
  - Resolve researchers via **ORCID Public API** (`pub.orcid.org/v3.0/expanded-search/?q=<query>` + `/v3.0/<ORCID>` with `Accept: application/json` — `A2` self-maintained employment, education, funding, and works). Note that real ORCID profiles can be sparse (blank employment or missing landmark works) while homonymous profiles can pull in an occasional mis-synced paper—always verify holistically across employment + full corpus!
- **Publications, Citations & Corresponding Emails:**
  - Query **OpenAlex** (`/authors`, `/works`, `/institutions`, `/funders` — `A4`) for publication counts, affiliation timelines, co-author clusters, and funder links. *(Note: unauthenticated requests share a small per-IP daily budget; summarize counts first. OpenAlex migrated work funding from legacy `grants: null` to top-level `funders` + `awards`!)*
  - Verify exact DOI bibliographic records and funder metadata via **CrossRef** (`api.crossref.org/works/<doi>` — `A1`/`A2`; **never** put a fake `example.org` email in `mailto:` as CrossRef may rate-limit `429`—use a clean UA or real contact, or fall back to `https://doi.org/<doi>` with `Accept: application/vnd.citationstyles.csl+json`; note pre-FundRef papers often have `funder: null`) or **DataCite** (`api.datacite.org/dois?query=<q>` for datasets, software, and Zenodo records).
  - For preprints and STEM/biomedical literature, query **arXiv API** (`export.arxiv.org/api/query`), **PubMed E-utilities** (`esearch`/`esummary` + **`efetch.fcgi?db=pubmed&id=<pmid>&retmode=xml`** for `GrantList` & affiliations!), and **Europe PMC** (`ebi.ac.uk/europepmc/webservices/rest/search?query=<q>&resultType=core&format=json` — **`resultType=core` is required** to return `grantsList`, author ORCIDs, and `commentCorrectionList`!).
  - **High-signal pivot:** Author emails in PDFs/preprints/corresponding-author fields often reveal institutional transitions years before a LinkedIn or corporate bio updates.

### Step 2 — Public Research Grants & Clinical Trials (`A1`)
- **U.S. Federal Science Grants:** Query **NSF Awards API** (`api.nsf.gov/services/v1/awards.json?pdPIName=<name>` or `keyword=<q>`) for PI/co-PI names, `piEmail`, `piId`, `ueiNumber`, `fundsObligatedAmt` (note: amendments can exceed initial `estimatedTotalAmt`), and start/expiration dates. *(Warning: `awardeeName=` and `printFields=` can be silently ignored by NSF v1—filter/verify locally!)*
- **EU Research Consortia:** Query **EU CORDIS** (`cordis.europa.eu/search?q=contenttype%3D%27project%27+AND+<term>&format=json` — items sit under `content.hits[].source`) for Horizon/FP project coordinators, partner institutions, and EU contributions. *(Warning: quoted person names match `fullcontent`, including linked co-authored publication lists—verify actual coordinator/participant role!)*
- **Clinical Trials:** Query **ClinicalTrials.gov API v2** (`clinicaltrials.gov/api/v2/studies?query.term=<q>`) for sponsors, collaborators, principal investigators, trial sites, and timeline updates.

### Step 3 — Patents, Inventors & Assignee Lineage (`A1` / `A4`)
- **Search & Retrieve Bibliographic Metadata (`A4` → Verify `A1` PDF!):** Query **Google Patents XHR** (`https://patents.google.com/xhr/query?url=q%3D(<query>)%26num%3D10&exp=`) and fetch full patent pages (`https://patents.google.com/patent/<PATENT_ID>/en`) to parse `<dd itemprop="assigneeOriginal|assigneeCurrent|legalStatusIfi">`, `<time itemprop="priorityDate">`, `<tr itemprop="legalEvents">` (camelCase plural), and `<meta name="DC.*">`.
  - **Mandatory `A1` PDF check:** Google Patents `A4` assignee harmonization can mis-normalize entities (e.g., mapping `"The Regents of the University of California"` to `"University of California, San Diego"`) or drop individual co-assignees! Always verify Page 1 of the linked USPTO/EPO PDF (`patentimages.storage.googleapis.com/*.pdf`) via `pypdf`/`pdftotext` for exact `A1` inventors, assignees, terminal disclaimers, and PTA days.
- **Always check 4 critical patent dimensions:**
  1. **Kind code:** Application (`A1`/`A2`/`A9` — unexamined/pending) vs. granted patent (`B1` granted *without* prior `A1` publication vs. `B2` granted *after* prior `A1` publication). Watch out: Google Patents may display `legalStatusIfi: "Granted"` on an `A1` page once the underlying application grants—pivot to the linked `B2` patent!
  2. **Original vs. Current Assignee:** Assignments/transfers expose corporate M&A, shell holding subsidiaries, or university tech-transfer licensing; also check whether the **inventor list narrowed** between `A1` publication and `B2` grant.
  3. **Priority date & patent family:** Earliest priority filing proves when a technology existed (`T1`); family members (`US`/`EP`/`WO`/`CN`/`JP`) reveal commercial target jurisdictions.
  4. **Legal status:** Active, expired, lapsed (unpaid maintenance fees), or abandoned.

### Step 4 — Court Judgments, Statutes & Regulatory Notices (`A1` / `A4`)
- **Open Authoritative Court & Statutory APIs (`A1`):**
  - **UK Courts & Tribunals:** `https://caselaw.nationalarchives.gov.uk/atom.xml?query=<q>` (official National Archives Find Case Law judgments) and `https://www.legislation.gov.uk/<type>/<year>/<num>/contents/data.xml` (compact metadata & structure; full statute at `/data.xml`).
  - **European Court of Human Rights (ECHR):** **HUDOC** REST JSON (`hudoc.echr.coe.int/app/query/results?query=contentsitename:ECHR+AND+<filter>&select=itemid,docname,kpdate,respondent,appno,doctype,importance,conclusion&sort=&start=0&length=10&rankingModelId=11111111-0000-0000-0000-000000000000` — **`&sort=` is mandatory** or HUDOC returns `404`!). Fetch full judgment HTML via `https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=<itemid>` (distinguish Grand Chamber `HEJUD` vs. Chamber vs. Legal Summary `002-*`!).
  - **EU Law & Official Journal:** When `eur-lex.europa.eu` serves an AWS WAF `202` challenge, prefer the direct key-free **EU Cellar REST** endpoint (`https://publications.europa.eu/resource/celex/<CELEX>` with `Accept: application/xml;notice=object` or `notice=branch`, `Accept-Language: eng`) or **Cellar SPARQL** (`https://publications.europa.eu/webapi/rdf/sparql`) using an exact typed literal (`"32016R0679"^^xsd:string` — avoid `FILTER(STR(...))` full-graph scans; note acts may carry two `entry-into-force` dates: entry into force vs. application).
  - **U.S. Patent Appeals, Regulatory & Enforcement Notices:** **U.S. Federal Circuit Opinions & Orders** (`https://www.cafc.uscourts.gov/home/case-information/opinions-orders/` — direct `A1` appellate PDFs bypassing CourtListener/PACER!), **Federal Register API v1** (`federalregister.gov/api/v1/documents.json?conditions[term]=<q>`), and **SEC Litigation Releases** (`sec.gov/litigation/litreleases`, custom `User-Agent`).
- **Verify Procedural Posture:** Distinguish a *complaint / allegation* (one party's pleading — `A2`/`A5` claim), an *indictment*, an *interim order*, a *final judgment*, and an *appeal/remand/reversal*.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `academic-legal-patents` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Patent assignee subsidiary, trial sponsor, grant recipient, or litigant entity | Corporate registry, UBO/PSC, parent/subsidiary ownership | [organizations.md](organizations.md) |
| Corresponding-author email, ORCID links, GitHub/code repo in paper/Zenodo | Selector attribution, commit emails, social persona | [selectors-and-people.md](selectors-and-people.md) |
| Author/lab domain, preprint server, project URL mentioned in paper/docket | DNS/RDAP, hosting, historical code/site lineage | [infrastructure.md](infrastructure.md) / [archives-historical.md](archives-historical.md) |
| Non-English patent (`CN`/`DE`/`JP`/`RU`), local court/gazette citation | Native-script legal/court terminology & variant search | [multilingual-search.md](multilingual-search.md) |

---

## 4. Common Traps and False Positives

- **Automated Author-Cluster Over-Merging (`OpenAlex` / `Google Scholar`):** Common names (e.g., `Wei Zhang`, `John Smith`, `Ahmet Yılmaz`) are routinely merged into one algorithmic author profile across unrelated fields. Cross-check ORCID, institutional history, and co-author neighborhoods before attributing a paper!
- **Patent Application ≠ Granted Patent ≠ Commercial Product:** A `WO`/`US...A1` publication only shows an application was filed—it may later be rejected, abandoned, or never commercialized.
- **Preprint ≠ Peer-Reviewed Publication:** `arXiv`, `bioRxiv`, and `medRxiv` papers are unrefereed `A2` preprints; check CrossRef/PubMed for whether a peer-reviewed version or **retraction/correction notice** exists!
- **Complaint Allegation ≠ Court Finding of Fact:** Quoting allegations from a civil complaint or lawsuit headline as proven fact is a classic legal OSINT error—always label procedural status (alleged, dismissed, settled, adjudicated, appealed).
- **WAF / Rate-Limit Traps on Academic & Legal Portals:** Several prominent portals (`dblp.org` Anubis PoW `202`, `api.semanticscholar.org` unauth `429`, `courtlistener.com` API v4 `401` / web WAF `202`/`403`, `eur-lex.europa.eu` WAF `202`, `canlii.org` & `austlii.edu.au` `403`, `ops.epo.org` `403`) block unauthenticated scripts—pivot cleanly without retrying in loops!

---

## 5. Access-Wall and Dead-End Fallbacks

- **CourtListener API v4 returns `401` (or web returns WAF `202`/`403`) / PACER is paywalled:** Use a user-supplied CourtListener token if available; otherwise pivot to direct official court opinion portals (**`cafc.uscourts.gov`** for Federal Circuit patent appeals, Supreme Court/Circuit sites), `search_web` with `site:courtlistener.com "<case_or_party>"` / `site:justia.com`, SEC litigation releases (`A1`), and Federal Register notices, logging PACER/docket-PDF gates as `Blocked (paywall/auth)`.
- **EUR-Lex returns `202` WAF challenge:** Query the open **EU Cellar REST** endpoint (`publications.europa.eu/resource/celex/<CELEX>`), **EU Cellar SPARQL** (`publications.europa.eu/webapi/rdf/sparql` with typed `"..."^^xsd:string`), or `search_web` `site:eur-lex.europa.eu "<CELEX>"`.
- **USPTO Open Data Portal (`api.uspto.gov` `401` / legacy `ptab-api` SPA redirect) or EPO OPS (`403`) is blocked:** Pivot to key-free **Google Patents** (`/xhr/query` + `/patent/<ID>/en`) **corroborated against linked `patentimages.storage.googleapis.com/*.pdf` front pages (`A1`)**, plus `cafc.uscourts.gov` for appeals and `search_web` `site:worldwide.espacenet.com` / `site:patentscope.wipo.int`.
- **OpenAlex hits shared-IP daily budget or Semantic Scholar returns `429`:** Pivot directly to **CrossRef**, **ORCID**, **ROR**, **Europe PMC**, **PubMed**, **arXiv**, and **DataCite** (all key-free and independent).

---

## 6. Verification Checklist

Before finalizing academic, patent, or legal findings:
- [ ] Did I disambiguate homonymous authors/inventors via ORCID, ROR/institution, email, or co-author chains instead of assuming name match = same person?
- [ ] Did I verify patent **kind code** (application vs. grant), **original vs. current assignee**, priority date, and legal status?
- [ ] Did I check whether an arXiv/preprint paper has a peer-reviewed CrossRef/PubMed twin or any retraction/erratum notice?
- [ ] Did I state exact **procedural posture** (allegation/complaint vs. judgment vs. appeal) and jurisdiction for every court or regulatory reference?
- [ ] Are paywalled/auth-gated dockets (`PACER`, `CourtListener v4`, `EPO OPS`) logged as `Blocked` rather than treated as "no lawsuits/patents exist"?

---

## 7. Open Sources, APIs, and Tools Toolbox

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Scholarly Graph & Authors** | `https://api.openalex.org/works?search=<q>&per-page=10` (also `/authors`, `/institutions`, `/funders`) | Key-free JSON (`A4`): shared IP budget; read top-level `funders` + `awards` (`grants` is legacy `null`) |
| **DOI Registry & Funders** | `https://api.crossref.org/works/<doi>` & `/works?query=<q>&rows=10`<br>Fallback: `https://doi.org/<doi>` (`Accept: application/vnd.citationstyles.csl+json`) | Key-free JSON (`A1`/`A2`): avoid fake `example.org` in `mailto:` (triggers `429`) |
| **Researcher Profiles** | `https://pub.orcid.org/v3.0/expanded-search/?q=<q>` & `/v3.0/<ORCID>` | Key-free JSON (`A2`): pass `Accept: application/json`; verify full corpus against homonym sync noise |
| **Research Institutions** | `https://api.ror.org/v2/organizations?query=<name>` | Key-free JSON (`A1`): canonical org IDs, domains, aliases, hierarchy |
| **Preprints & Datasets** | `https://export.arxiv.org/api/query?search_query=<q>&max_results=10`<br>`https://api.datacite.org/dois?query=<q>&page[size]=10` | Key-free Atom XML (`A2` arXiv) & JSON (`A1` DataCite/Zenodo) |
| **Biomedical & Life Sciences** | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/{esearch,esummary,efetch}.fcgi?db=pubmed&...`<br>`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<q>&resultType=core&format=json` | Key-free (`A1`/`A2`): use PubMed `efetch` XML and Europe PMC `resultType=core` for grants & ORCIDs |
| **Research Grants & Trials** | `https://api.nsf.gov/services/v1/awards.json?pdPIName=<name>` (or `keyword=<q>`)<br>`https://cordis.europa.eu/search?q=contenttype%3D%27project%27+AND+<q>&format=json`<br>`https://clinicaltrials.gov/api/v2/studies?query.term=<q>&pageSize=10` | Key-free JSON (`A1`): check NSF `fundsObligatedAmt` (not ignored `awardeeName`); check CORDIS `content.hits[].source` role |
| **Patents Search & `A1` PDFs** | `https://patents.google.com/xhr/query?url=q%3D(<q>)%26num%3D10&exp=`<br>`https://patents.google.com/patent/<PATENT_ID>/en` + linked `patentimages.storage.googleapis.com/*.pdf` | Key-free (`A4` → `A1` PDF): parse `itemprop="assigneeOriginal|assigneeCurrent|legalEvents"` & verify assignees/inventors on PDF Page 1 |
| **UK Case Law & Statutes** | `https://caselaw.nationalarchives.gov.uk/atom.xml?query=<q>&per_page=10`<br>`https://www.legislation.gov.uk/<type>/<year>/<num>/contents/data.xml` (full: `/data.xml`) | Key-free Atom/XML (`A1`): use `/contents/data.xml` for lightweight enactment/validity metadata |
| **ECHR Judgments (HUDOC)** | `https://hudoc.echr.coe.int/app/query/results?query=contentsitename:ECHR+AND+<filter>&select=itemid,docname,kpdate,respondent,appno,doctype,importance,conclusion&sort=&start=0&length=10&rankingModelId=11111111-0000-0000-0000-000000000000`<br>Full text: `https://hudoc.echr.coe.int/app/conversion/docx/html/body?library=ECHR&id=<itemid>` | Key-free JSON/HTML (`A1`): **`&sort=` is required** (404 without it!) |
| **EU Law (Cellar REST & SPARQL)** | `https://publications.europa.eu/resource/celex/<CELEX>` (`Accept: application/xml;notice=object`, `Accept-Language: eng`)<br>`https://publications.europa.eu/webapi/rdf/sparql?query=<SPARQL>` | Key-free (`A1`): direct fallback for EUR-Lex WAF `202`; use typed `"..."^^xsd:string` in SPARQL |
| **U.S. Courts, Fed. Reg. & SEC** | `https://www.cafc.uscourts.gov/home/case-information/opinions-orders/`<br>`https://www.federalregister.gov/api/v1/documents.json?conditions[term]=<q>&per_page=10`<br>`https://www.sec.gov/litigation/litreleases` (custom `User-Agent`) | Key-free (`A1`): Federal Circuit patent-appeal PDFs, U.S. regulatory notices & SEC civil actions |
| **Auth / Web-Search Portals** | `CourtListener` (`api/rest/v4/` `401` token; web `403`), `USPTO ODP` (`api.uspto.gov` `401`), `Semantic Scholar` (`429`), `EPO OPS` (`403`), `DBLP` (`202` PoW) | Pivot via `search_web` `site:` dorks, `cafc.uscourts.gov`, or user-supplied API token; log gates `Blocked` |

**Local tools to leverage when installed:** `curl`, `pdftotext` / `pypdf` (for `A1` patent/paper/judgment PDFs — run `check_tools.py --family academic --json`), `tesseract` (for scanned court exhibits). See [local-tools.md](local-tools.md).
