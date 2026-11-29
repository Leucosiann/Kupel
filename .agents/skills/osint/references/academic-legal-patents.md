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
  - Resolve researchers via **ORCID Public API** (`pub.orcid.org/v3.0/expanded-search/?q=<query>` + `/v3.0/<ORCID>` with `Accept: application/json` — `A2` self-maintained employment, education, funding, and works).
- **Publications, Citations & Corresponding Emails:**
  - Query **OpenAlex** (`/authors`, `/works`, `/institutions`, `/funders` — `A4`) for publication counts, affiliation timelines, co-author clusters, and funder links. *(Note: unauthenticated requests share a small per-IP daily budget; summarize counts first and use exact IDs/filters!)*
  - Verify exact DOI bibliographic records and funder metadata via **CrossRef** (`api.crossref.org/works/<doi>` — `A1`/`A2`) or **DataCite** (`api.datacite.org/dois?query=<q>` for datasets, software, and Zenodo records).
  - For preprints and STEM/biomedical literature, query **arXiv API** (`export.arxiv.org/api/query`), **PubMed E-utilities** (`esearch`/`esummary`), and **Europe PMC** (`ebi.ac.uk/europepmc/webservices/rest/search` — includes structured grant IDs and funders).
  - **High-signal pivot:** Author emails in PDFs/preprints/corresponding-author fields often reveal institutional transitions years before a LinkedIn or corporate bio updates.

### Step 2 — Public Research Grants & Clinical Trials (`A1`)
- **U.S. Federal Science Grants:** Query **NSF Awards API** (`api.nsf.gov/services/v1/awards.json?keyword=<q>` or `pdPIName=<name>`) for PI/co-PI names, awardee institution, exact USD obligation, and start/expiration dates.
- **EU Research Consortia:** Query **EU CORDIS** (`cordis.europa.eu/search?q=contenttype%3D%27project%27+AND+<term>&format=json`) for Horizon/FP project coordinators, partner institutions, EU contribution amounts, and linked deliverables.
- **Clinical Trials:** Query **ClinicalTrials.gov API v2** (`clinicaltrials.gov/api/v2/studies?query.term=<q>`) for sponsors, collaborators, principal investigators, trial sites, and timeline updates.

### Step 3 — Patents, Inventors & Assignee Lineage (`A1` / `A4`)
- **Search & Retrieve Bibliographic Metadata:** Query **Google Patents XHR** (`https://patents.google.com/xhr/query?url=q%3D(<query>)%26num%3D10&exp=` — `A4` mirroring `A1` patent offices) and fetch full patent pages (`https://patents.google.com/patent/<PATENT_ID>/en`) to parse Dublin Core `<meta name="DC.*">` tags (`DC.title`, `DC.date`, `DC.contributor` with `scheme="inventor"` vs. `scheme="assignee"`, `DC.relation` citations) plus legal-status events.
- **Always check 4 critical patent dimensions:**
  1. **Kind code:** Application (`A1`/`A2`/`A9` — unexamined/pending) vs. granted patent (`B1`/`B2`/`C`). Never describe an `A1` application as a "granted patent"!
  2. **Original vs. Current Assignee:** Assignments/transfers expose corporate M&A, shell holding subsidiaries, or university tech-transfer licensing.
  3. **Priority date & patent family:** Earliest priority filing proves when a technology existed (`T1`); family members (`US`/`EP`/`WO`/`CN`/`JP`) reveal commercial target jurisdictions.
  4. **Legal status:** Active, expired, lapsed (unpaid maintenance fees), or abandoned.

### Step 4 — Court Judgments, Statutes & Regulatory Notices (`A1` / `A4`)
- **Open Authoritative Court & Statutory APIs (`A1`):**
  - **UK Courts & Tribunals:** `https://caselaw.nationalarchives.gov.uk/atom.xml?query=<q>` (official National Archives Find Case Law judgments) and `https://www.legislation.gov.uk/<type>/<year>/<num>/data.xml` (enacted UK statutes).
  - **European Court of Human Rights (ECHR):** **HUDOC** REST JSON (`hudoc.echr.coe.int/app/query/results?query=contentsitename:ECHR+AND+<filter>&select=itemid,docname,kpdate,respondent,conclusion&start=0&length=10&rankingModelId=11111111-0000-0000-0000-000000000000`).
  - **EU Law & Official Journal:** When `eur-lex.europa.eu` serves an AWS WAF `202` challenge, query the authoritative **EU Publications Office Cellar SPARQL** endpoint (`https://publications.europa.eu/webapi/rdf/sparql`) by CELEX ID or title.
  - **U.S. Federal Regulatory & Enforcement Notices:** **Federal Register API v1** (`federalregister.gov/api/v1/documents.json?conditions[term]=<q>`) and **SEC Litigation Releases** (`sec.gov/litigation/litreleases`, custom `User-Agent`).
- **Verify Procedural Posture:** Distinguish a *complaint / allegation* (one party's pleading — `A2`/`A5` claim), an *indictment*, an *interim order*, a *final judgment*, and an *appeal/reversal*.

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

- **CourtListener API v4 returns `401` (or web returns WAF `202`/`403`) / PACER is paywalled:** Use a user-supplied CourtListener token if available; otherwise pivot to `search_web` with `site:courtlistener.com "<case_or_party>"`, `site:justia.com`, official court PDF opinions, SEC litigation releases (`A1`), and Federal Register notices, logging PACER/docket-PDF gates as `Blocked (paywall/auth)`.
- **EUR-Lex returns `202` WAF challenge:** Query the open **EU Cellar SPARQL** endpoint (`publications.europa.eu/webapi/rdf/sparql`) or `search_web` `site:eur-lex.europa.eu "<CELEX>"`.
- **USPTO / EPO OPS returns `403` / connection reset:** Pivot to key-free **Google Patents** (`/xhr/query` + `/patent/<ID>/en` Dublin Core metadata) plus `search_web` `site:worldwide.espacenet.com` or `site:patentscope.wipo.int`.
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
| **Scholarly Graph & Authors** | `https://api.openalex.org/works?search=<q>&per-page=10` (also `/authors`, `/institutions`, `/funders`) | Key-free JSON (`A4`): shared IP free daily budget (free key raises quota) |
| **DOI Registry & Funders** | `https://api.crossref.org/works/<doi>` & `/works?query=<q>&rows=10` | Key-free JSON (`A1`/`A2`): polite `User-Agent` with contact email recommended |
| **Researcher Profiles** | `https://pub.orcid.org/v3.0/expanded-search/?q=<q>` & `/v3.0/<ORCID>` | Key-free JSON (`A2`): pass header `Accept: application/json` |
| **Research Institutions** | `https://api.ror.org/v2/organizations?query=<name>` | Key-free JSON (`A1`): canonical org IDs, domains, aliases, hierarchy |
| **Preprints & Datasets** | `https://export.arxiv.org/api/query?search_query=<q>&max_results=10`<br>`https://api.datacite.org/dois?query=<q>&page[size]=10` | Key-free Atom XML (`A2` arXiv) & JSON (`A1` DataCite/Zenodo) |
| **Biomedical & Life Sciences** | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=<q>&retmode=json`<br>`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<q>&format=json` | Key-free JSON (`A1`/`A2`); Europe PMC includes structured grant & funder links |
| **Research Grants & Trials** | `https://api.nsf.gov/services/v1/awards.json?keyword=<q>`<br>`https://cordis.europa.eu/search?q=contenttype%3D%27project%27+AND+<q>&format=json`<br>`https://clinicaltrials.gov/api/v2/studies?query.term=<q>&pageSize=10` | Key-free JSON (`A1`): U.S. NSF awards, EU Horizon/CORDIS consortia, clinical trials |
| **Patents Search & Biblio** | `https://patents.google.com/xhr/query?url=q%3D(<q>)%26num%3D10&exp=`<br>`https://patents.google.com/patent/<PATENT_ID>/en` | Key-free JSON/HTML (`A4` mirroring `A1`): parse `<meta name="DC.*">` & assignee/inventor schemes |
| **UK Case Law & Statutes** | `https://caselaw.nationalarchives.gov.uk/atom.xml?query=<q>&per_page=10`<br>`https://www.legislation.gov.uk/<type>/<year>/<num>/data.xml` | Key-free Atom/XML (`A1`): official UK National Archives judgments & statutes |
| **ECHR Judgments (HUDOC)** | `https://hudoc.echr.coe.int/app/query/results?query=contentsitename:ECHR+AND+<filter>&select=itemid,docname,kpdate,respondent,conclusion&start=0&length=10&rankingModelId=11111111-0000-0000-0000-000000000000` | Key-free JSON (`A1`): European Court of Human Rights rulings |
| **EU Law (Cellar SPARQL)** | `https://publications.europa.eu/webapi/rdf/sparql?query=<SPARQL>` | Key-free SPARQL XML/JSON (`A1`): open fallback when `eur-lex.europa.eu` serves WAF `202` |
| **U.S. Regulatory & SEC Lit.** | `https://www.federalregister.gov/api/v1/documents.json?conditions[term]=<q>&per_page=10`<br>`https://www.sec.gov/litigation/litreleases` (custom `User-Agent`) | Key-free JSON/HTML (`A1`): U.S. Federal Register rules/notices & SEC civil actions |
| **Auth / Web-Search Portals** | `CourtListener` (`api/rest/v4/` needs free token), `Semantic Scholar` (`429` unauth), `EPO OPS` (`403` unauth), `DBLP` (`202` PoW) | Pivot via `search_web` `site:` dorks or user-supplied API token; log gates `Blocked` |

**Local tools to leverage when installed:** `curl`, `pdftotext` / `pypdf` (for patent/paper/judgment PDFs), `tesseract` (for scanned court exhibits). See [local-tools.md](local-tools.md).
