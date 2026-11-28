# Multilingual and Multi-Script OSINT Search Guide

Load this reference whenever an investigation touches a non-English country,
organization, person, document, sign, or non-Latin script (Turkish, Cyrillic,
Arabic, CJK, Greek, accented European scripts).

> **Core Principle:** Searching a non-English target only in English misses the
> majority of primary `A1`/`A2` sources and traps you in stale `A4` English
> secondary summaries. Always query in the target's **native language and
> native script**, while preserving verbatim original spellings alongside any
> translation in your report.

---

## 1. When to Load and Core Questions

**Triggers:** Target entity, individual, sign, document, or event originates in
a non-English jurisdiction; personal/company names contain diacritics or
non-Latin scripts; English search hits return thin or circular secondary
summaries.

**Core questions answered:**
- What are the exact native-language legal, institutional, and technical search terms for this jurisdiction?
- Which spelling, diacritic, transliteration, and name-order variants must be tested to avoid false negatives?
- Which regional search engines, government domain patterns, and local sources index primary records that English web search misses?

---

## 2. Four-Step Multilingual Search Workflow

### Step 1 — Generate Native-Language Primary Terms FIRST
Never search only an English translation of a legal or institutional concept.
Translate the **investigation intent** into the jurisdiction's native official
vocabulary:

| Concept | TR (Turkish) | DE (German) | FR (French) | NL (Dutch) | ES (Spanish) | RU (Russian) | AR (Arabic) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Company / Assoc. Registry** | Ticaret Sicili / MERSİS / DERBİS | Handelsregister / Vereinsregister (VR) | RCS / INSEE / SIREN / RNA | Kamer van Koophandel (KvK) | Registro Mercantil / Asociaciones | ЕГРЮЛ / ИНН / ОГРН | السجل التجاري |
| **Legal Notice / Bylaws** | Künye / İletişim / Tüzük / KVKK | Impressum / Satzung / Datenschutz | Mentions légales / Statuts | Colofon / Statuten / Privacyverklaring | Aviso legal / Estatutos | Реквизиты / Устав | من نحن / النظام الأساسي |
| **Annual / Transparency Filings** | Faaliyet Raporu / KAP | Geschäftsbericht / Jahresbericht / Transparenzbericht / Bestätigungsvermerk / Bundesanzeiger | Rapport annuel / Bilans | Jaarverslag / ANBI | Memoria anual / Cuentas | Годовой отчёт / Бухгалтерская отчётность | التقرير السنوي / القوائم المالية |
| **Board / Officers / Charity** | Yönetim Kurulu / Ortaklık / Vakıf | Geschäftsführer / Vorstand (§ 26 BGB) / Präsidium / Gemeinnützigkeit (Freistellungsbescheid) | Dirigeants / Bénéficiaires | Bestuur / UBO | Administradores / Junta | Учредитель / Генеральный директор | مجلس الإدارة / المالك المستفيد |
| **Public Tenders / Grants** | İhale / EKAP | Ausschreibung / Vergabe | Marchés publics | Aanbesteding | Licitación / Contratación | Госзакупки / Тендер | مناقصة / عطاءات |
| **Court / Official Gazette** | Resmî Gazete / Emsal Karar | Urteil / Amtsblatt | Journal officiel / Jugement | Staatscourant / Rechtspraak | BOE / Sentencia | Судебное решение / Арбитраж | الجريدة الرسمية / حكم قضائي |

### Step 2 — Expand Diacritic, Transliteration & Name-Order Variants
Build a bounded variant list before concluding a selector has zero hits:
- **Turkish:** Pair ASCII-folded and native forms (`ı/i`, `İ/I`, `ş/s`, `ğ/g`,
  `ç/c`, `ö/o`, `ü/u` — e.g., `Fatih Çelik` ↔ `Fatih Celik`, `Şirket` ↔ `Sirket`).
  Watch uppercase `I`/`İ` case-folding bugs in search engines and APIs!
- **Cyrillic (RU/UK/BG/SR):** Search **native Cyrillic first**, then test
  multiple Romanizations (`Aleksandr` / `Alexander`, `Sergei` / `Sergey`,
  `Yuri` / `Yury` / `Iurii`, `Volodymyr` vs. `Vladimir`, `Kyiv` vs. `Kiev`,
  patronymics included vs. omitted).
- **Arabic / Persian:** Search **native Arabic script** (with and without `ال`
  prefix, `أ/إ/آ/ا` hamza normalization, `ة/ه`, `ي/ى`), plus common Latin
  transliterations (`al-`/`el-`, `Mohammed`/`Muhammad`/`Mohamed`, `Hussein`/`Hussain`).
- **Germanic / Nordic / Central European:** Expand umlauts and ligatures
  (`ä/ae`, `ö/oe`, `ü/ue`, `ß/ss`, `ø/oe`, `å/aa`, Polish `ł/l`, Czech `ř/r`).
- **East Asian (ZH/JA/KO):** Test **native script** (Simplified vs. Traditional
  Chinese!), **family-name-first** vs. given-name-first order, and
  romanization systems (Pinyin vs. Wade-Giles; Revised Romanization vs.
  McCune-Reischauer in Korean).
- **Spanish / Portuguese:** Include both single surname and compound dual
  surnames (`Paternal + Maternal`, e.g., `García López`).

### Step 3 — Target Native Government, Academic & Regional Surfaces
- **Country-TLD official filters:** Use `site:.gov.<cc>`, `site:.gob.<cc>`,
  `site:.gouv.<cc>`, `site:.edu.<cc>`, `site:.org.<cc>`, `site:.ac.<cc>` paired
  with native-script quotes (`"..."`) and `filetype:pdf` (annual reports,
  gazettes, tender PDFs, court rulings).
- **Regional search engines (when global English engines under-index):**
  - **Yandex** (`yandex.com` / `yandex.ru`): Strongest open index for Russian,
    Eastern European, Central Asian, and Turkish web + **unmatched reverse
    image search** for Eurasian landmarks and Cyrillic signs.
  - **Naver / Kakao** (South Korea), **Baidu / Bing CN** (Mainland China),
    **Seznam** (Czechia), **Yahoo! Japan** (Japan).
- **Cross-check international open mirrors** when local portals are gated by
  WAF/CAPTCHA/login (see [organizations.md](organizations.md) §5): GLEIF LEI
  returns native-script `legalName` plus transliterated names; WIPO Madrid
  lists international trademarks from local offices; Wikidata (`www.wikidata.org/w/api.php`)
  maps multilingual entity aliases (`wbsearchentities`) and official URLs (`P856`).

### Step 4 — Guard Against Translation Drift
- Always quote the **verbatim native-language string** first, followed by a
  concise translation in brackets: e.g., `"Stichting Bellingcat" [Bellingcat Foundation]`.
- **Never trust machine translation of legal forms or roles blindly:** e.g.,
  `Stichting` (Dutch foundation), `GmbH` (German LLC), `A.Ş.` (Turkish joint-
  stock company), `Ltd.` (UK private limited), `ООО` (Russian LLC) carry
  distinct statutory disclosure rules.
- Verify **dates and numbers** in local formats: `DD/MM/YYYY` vs. `MM/DD/YYYY`,
  comma decimal vs. dot thousand separators (`1.250,50 €` ≠ `$1,250.50`!).

---

## 3. High-Value Pivot Outputs

| Observed Fact in `multilingual-search` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Native legal name, registry ID (`KvK`, `MERSİS`, `SIREN`, `ИНН`), gazette PDF | Official registry & corporate lineage | [organizations.md](organizations.md) |
| Native-script name, handle transliteration, local forum/bio | Cross-platform & cross-script persona linking | [selectors-and-people.md](selectors-and-people.md) |
| Foreign street sign, storefront text, regional license plate/domain | Geolocation, local maps & signage matching | [media-and-location.md](media-and-location.md) |
| Country-specific domain (`example.de`, `.tr`, `.jp`) or local Wayback capture | RDAP/WHOIS, historical local-language captures | [infrastructure.md](infrastructure.md) / [archives-historical.md](archives-historical.md) |

---

## 4. Common Traps and False Positives

- **English-Only Tunnel Vision:** Concluding an entity has "little public
  presence" after searching only in English when hundreds of native-language
  filings, news articles, and registries exist.
- **Transliteration Collision:** Romanizing a non-Latin name collapses distinct
  native spellings into one ambiguous Latin string (increasing false-positive
  entity merges). Anchor back to native script whenever possible!
- **Date & Number Locale Confusion:** Misreading `04/05/2025` (4 May vs. April
  5) or European comma decimals in financial filings (`12,500` vs. `12.5`).
- **False Cognates & Registry-Mirror Translation Drift:** Translating
  `Prokurist`, `Gerente`, `Yönetim Kurulu Üyesi`, German `Vorstand` (`§ 26 BGB`
  statutory legal representative) vs. `Präsidium` (supervisory board), or tax
  status (`Gemeinnützigkeit`) loosely into "CEO", "Board", or "charitable
  corporation" obscures statutory authority. Even authoritative mirrors carry
  label artifacts—e.g., GLEIF Registration Authority umbrella codes can label
  German `VR` (*Vereinsregister*) entries as `"Commercial Register"`, and
  upstream GLEIF address typos frequently propagate into Wikidata (`P159`)
  alongside stale historical addresses (`P6375`). Always cross-verify against
  live native `A2` *Impressum*/statutory texts.

---

## 5. Verification Checklist

Before finalizing cross-lingual findings:
- [ ] Did I query in the target's **native language and native script**, not just English translations?
- [ ] Did I test key diacritic, transliteration, and name-order variants before logging a zero-hit bounded negative?
- [ ] Are verbatim native spellings, legal forms, and locale-specific date/number formats preserved accurately?
- [ ] Did I use `site:.gov.<cc>` / `filetype:pdf` and global open mirrors (GLEIF, Wikidata, WIPO) when local portals blocked direct HTTP?

---

## 6. Open Sources, APIs, and Tools Toolbox

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Multilingual Entity Aliases** | `https://www.wikidata.org/w/api.php?action=wbsearchentities&search=<term>&language=<iso2>&format=json`<br>Entity claims: `action=wbgetentities&ids=<QID>&format=json` (custom `User-Agent`) | Key-free JSON (`A4`): labels/aliases across scripts + official IDs (watch stale addresses/upstream typos) |
| **Wikipedia Cross-Language Links** | `https://<lang>.wikipedia.org/w/api.php?action=query&titles=<title>&prop=langlinks&lllimit=50&format=json` | Key-free JSON (`A4`): quickly reveals native-script spelling of organizations, places & public figures |
| **Global Multilingual Legal Names & Codes** | `https://api.gleif.org/api/v1/lei-records?filter[fulltext]=<name>`<br>Code resolvers: `/api/v1/entity-legal-forms/<code>`, `/api/v1/registration-authorities/<code>` | Key-free JSON (`A1`): native `legalName`, ELF local legal form & court authority (check `VR` vs. umbrella `"Commercial Register"` label) |
| **Native Government / PDF Dorks** | `site:.gov.<cc> "<native_term>"`, `site:.gob.<cc> filetype:pdf "<entity>"`, `site:resmigazete.gov.tr "<unvan>"` | Works even when local government portals block direct `curl`/API requests |
| **Regional Search & Visual Engines** | Yandex (`yandex.com`), Naver (`naver.com`), Baidu (`baidu.com`), Seznam (`seznam.cz`) | Essential when English engines under-index local sites or Eurasian imagery |
