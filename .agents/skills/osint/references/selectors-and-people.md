# Selectors and People Module (Archetype: Ambiguous / Identity)

Load this module when the seed or pivot involves usernames/handles, email
addresses, phone number structures, personal names/aliases, public social
profiles, biographies, or attributing accounts/assets to a public persona or
organization role.

> **Core Risk:** This archetype has the **highest false-positive rate in OSINT**.
> Treat every unverified handle or name match as a *candidate*, never a confirmed
> match, until verified under the Entity Resolution rules in
> [epistemics-and-verification.md](epistemics-and-verification.md#4-entity-resolution-framework).

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Username/handle (`@handle`), email address, phone number,
personal name + context, public profile URL, PGP key ID, author/byline name,
or distinctive avatar/bio text.

**Core questions answered:**
- Which public accounts, publications, or domains are verifiably linked to this selector?
- Do two or more accounts/selectors belong to the same underlying actor (Entity Resolution)?
- What public affiliations, timelines, geographic/linguistic cues, and corroborating artifacts exist?
- Which matching hits are collisions (different people sharing a name/handle) or impersonations?

---

## 2. Selector Analysis and Collection Sequence

### Step 1 — Classify Selector Entropy FIRST
Before searching, estimate collision risk:
- **High-entropy (low collision):** Unique custom-domain email (`alice@niche-org.io`),
  PGP fingerprint, unusual multi-part handle (`kestrel_4829_eu`), rare full name
  paired with specific city/profession.
- **Medium-entropy:** Standard developer/researcher handle (`acme_sec`, `nora_osint`),
  freemail with distinctive local part.
- **Low-entropy (high collision — extreme caution):** Common names (`Mehmet Yılmaz`,
  `John Smith`), short generic handles (`alex`, `dev99`, `shadow`), bare first
  names. **Never search a low-entropy selector without adding a disambiguating
  anchor** (organization, domain, location, niche topic, timeframe).

### Step 2 — Decompose the Raw Selector
- **Email (`local@domain`):**
  1. Check domain type: **Custom/corporate domain** → immediately pivot to
     [infrastructure.md](infrastructure.md) to verify the org, MX, website, and
     staff pages. **Freemail** (`gmail.com`, `proton.me`, etc.) → extract the
     local part as a candidate handle (watch for dot-insensitivity in Gmail and
     `+tag` sub-addressing).
  2. Search exact email in quotes across public web, public GitHub/GitLab
     commits/profiles, PGP keyservers, academic papers/PDFs, and `security.txt`.
  3. Check public Gravatar / Libravatar profile hashes passively if applicable
     (note: hash match confirms the same email registered that avatar, not
     automatically real-world identity).
- **Username / Handle:**
  1. Preserve exact spelling AND record plausible variants (separator swaps
     `_` / `-` / `.`, dropped numbers, camelCase vs. lowercase, diacritic/script
     variants like `ş/s`, `ı/i`, `ö/o`).
  2. Search high-signal open platforms and **passive public APIs** first before
     broad noisy handle enumerations: personal domains (including WordPress
     `/wp-json/wp/v2/`), GitHub/GitLab public user APIs, Bluesky AppView API
     (`public.api.bsky.app` + `_atproto` / `.well-known/atproto-did`), Mastodon
     API (`/api/v1/accounts/lookup` + `rel="me"` `verified_at`), YouTube, Reddit,
     Hacker News, ORCID/Google Scholar, and Wayback CDX.
  3. Distinguish **existence** (a profile URL resolves) from **identity match**
     (that profile actually belongs to the target!).
- **Phone Number (Passive Structural Analysis Only):**
  1. Parse E.164 structure: country code, geographic area code vs. mobile/VoIP/
     toll-free prefix, number validity.
  2. Search exact formatted variants (`+CC NNN...`, local format, hyphen/space
     variants) in public business directories, corporate contact pages, legal
     imprints, and archived web pages.
  3. **Do not call, text, probe messaging apps with active account checks, or
     trigger verification codes.**
- **Personal Name / Alias:**
  1. Account for transliterations, middle initials, maiden/married names, and
     cultural naming orders (given-family vs. family-given).
  2. Anchor every search with at least one known attribute (employer, domain,
     publication, location, handle, project).

### Step 3 — Harvest Profile Anchors (Build the Evidence Graph)
For each candidate profile/page observed (`A2`/`A3`/`A4`), capture:
- Exact URL, UTC observation timestamp, handle, display name, bio text, stated
  location, account creation/activity dates (when publicly visible).
- **Outbound links** (personal site, Linktree, other social URLs, GitHub, email).
- **Bidirectional verification checks:** Does Profile A link to Website B *and*
  does Website B link back to Profile A? (Upgrades to *Strong Bidirectional Anchor*!)
- **Visual & content anchors:** Avatar/banner image (pivot to
  [media-and-location.md](media-and-location.md)), pinned posts, recurring
  projects, public repositories, co-authors, conference bios, podcasts, news
  bylines.
- **Temporal & linguistic signals:** Primary language(s), regional spelling
  (US vs. UK, local idioms), active posting timezone windows (supporting signal
  only — never standalone proof).

### Step 4 — Apply Strict Entity Resolution
Before merging any two candidate accounts `A` and `B`, explicitly test BOTH:
1. **Supporting anchors:** Bidirectional link? Shared custom domain/PGP/verified
   rel="me"? ≥2 independent non-trivial overlaps (avatar + bio + niche + project)?
2. **Contradiction check (mandatory!):** Are account eras compatible? Do stated
   locations, languages, professions, or networks conflict? Could one account be
   a fan, parody, squatter, or unrelated person with the same common handle?

Assign an explicit verdict from
[epistemics-and-verification.md](epistemics-and-verification.md#entity-resolution-verdicts):
`Confirmed Same Entity` | `Confirmed Related Entities` |
`Probable Same Entity` | `Unresolved / Candidate` |
`Confirmed Distinct Entities`.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `selectors-and-people` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Personal website, custom email domain, linked project URL, Mastodon instance | Domain, DNS, CT logs, WHOIS, site code | [infrastructure.md](infrastructure.md) |
| Profile avatar, banner, uploaded photo, linked PDF resume/paper | Reverse visual search, EXIF/PDF metadata, background location | [media-and-location.md](media-and-location.md) |
| Employer, board role, founded org, registered author affiliation | Corporate registry, official staff directory | [organizations.md](organizations.md) |
| Historical handle/bio change or deleted social profile | Pre-edit bio, old links, deleted posts | [archives-historical.md](archives-historical.md) / [pivot-and-workflows.md](pivot-and-workflows.md) |
| Email selector, crypto wallet/ENS in bio, or non-Latin name | Breach metadata, on-chain flows, native-script variants | [breaches-and-exposure.md](breaches-and-exposure.md) / [financial-crypto.md](financial-crypto.md) / [multilingual-search.md](multilingual-search.md) |
| Researcher name, ORCID, co-author, patent inventor, or court party | Publications, grants, patent assignees, official judgments | [academic-legal-patents.md](academic-legal-patents.md) |

---

## 4. Common Traps and False Positives

- **Handle Collision Fallacy:** Seeing `targethandle` on GitHub and `targethandle`
  on Instagram/Steam/Reddit and assuming they are the same person without a
  corroborating anchor.
- **Unidirectional Impersonation:** Account B puts Person A's name, photo, and
  website in its bio, while Person A's official website does *not* link back to
  Account B. Unidirectional links never confirm ownership.
- **Aggregator / People-Search Pollution (`A4`/`A5`):** Commercial data brokers
  and scrape aggregators frequently merge people with similar names, former
  residents of the same address, or relatives. Never cite them as confirmed facts.
- **Stale Profiles & Role Drift:** A 2020 bio or cached LinkedIn snippet listing
  an employer does not establish current employment. Always cite capture/edit
  context.
- **Username Recycling:** On platforms that allow handle changes or account
  deletion, a handle seen in a 2019 archive may belong to a completely different
  owner today.
- **Commit Author Spoofing:** Git `user.name` and `user.email` are arbitrary
  local config strings unless cryptographically signed (`Verified` GPG/SSH
  commit) or corroborated by repo ownership/context.

---

## 5. Access-Wall and Dead-End Fallbacks

Social platforms aggressively gate content behind login walls. Never bypass
authentication; pivot systematically:

- **Profile behind login wall (X, Instagram, LinkedIn, Facebook, TikTok):**
  1. Distinguish **soft authwalls** (e.g., LinkedIn/X where a single passive
     unauthenticated GET may expose public `<meta>`, JSON-LD, or shortlinks like
     `t.co` expandable via non-following `GET` → log as `Partial / Blocked
     beyond public preview`) from **hard authwalls** (e.g., Instagram returning
     an opaque login shell → log as `Blocked (login wall)`).
  2. Search exact handle, quoted name + affiliation, or exact profile URL via
     search engines (`site:linkedin.com/in "..."`, `site:x.com "handle"`) —
     never trust AI search summaries for live account status without primary
     `A1`/`A2` verification.
  3. Check Wayback Machine / public web archives for historical captures.
  4. Pivot to open, indexable surfaces and passive APIs: personal blog/domain,
     GitHub/GitLab APIs, YouTube, Substack/Medium, Mastodon/Bluesky APIs,
     conference/podcast speaker pages, company "Team/About" pages, news quotes,
     academic profiles (ORCID, Scholar).
  5. Never claim a gated profile lacks activity or does not exist.
- **Exact handle returns zero hits:**
  - Try separator/numeric variants, check if the handle is actually a display
    name vs. URL slug, or pivot via avatar image / bio phrase / linked email
    domain instead.
- **Too many collisions for a common name:**
  - Stop broad searching; list the top disambiguating anchors needed (org,
    region, timeframe, handle) or report the distinct candidate clusters without
    guessing which one is the target.

---

## 6. Verification Checklist

Before finalizing identity or attribution claims:
- [ ] Did I assess selector entropy and actively test for name/handle collisions?
- [ ] Is every `Confirmed Same Entity` link backed by a *Strong Technical or Bidirectional Anchor* (not a unidirectional claim or weak overlap)?
- [ ] Did I run a contradiction check (timelines, geography, language, affiliations) before merging candidates?
- [ ] Are login-walled platforms explicitly recorded as `Blocked` rather than "not found"?
- [ ] Are historical bios, archived handles, and third-party aggregators clearly labeled by authority tier (`A3`/`A4`/`A5`) and date?

---

## 7. Open Sources, APIs, and Tools Toolbox

Direct open endpoints and datasets for passive selector & profile lookup:

| Capability | Direct Endpoint / Technique | Auth / Notes |
| :--- | :--- | :--- |
| **GitHub / GitLab Profiles & Commit Emails** | `https://api.github.com/users/<handle>` (& `/repos`, `/events/public`)<br>Append `.patch` to any public GitHub commit URL (`.../commit/<sha>.patch`) to inspect raw author name/email headers<br>`https://gitlab.com/api/v4/users?username=<handle>` | Key-free JSON (`A2`); note commit `From:` headers can be spoofed unless GPG-verified |
| **Cryptographic Proofs & PGP** | `https://keybase.io/_/api/1.0/user/lookup.json?usernames=<handle>`<br>`https://keys.openpgp.org/pks/lookup?op=index&options=mr&search=<email>`<br>`https://keyserver.ubuntu.com/pks/lookup?op=index&options=mr&search=<query>` | Key-free (`A1`/`A2`); Keybase returns signed cross-platform proofs & PGP keys |
| **Fediverse & Bluesky** | `https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=<handle>`<br>`https://<instance>/api/v1/accounts/lookup?acct=<handle>`<br>`https://<domain>/.well-known/webfinger?resource=acct:<user>@<domain>` | Key-free JSON (`A2`); check `verified_at` for `rel="me"` |
| **Developer & Forum Accounts** | `https://hn.algolia.com/api/v1/users/<handle>` (& `/search?tags=author_<handle>`)<br>`https://api.stackexchange.com/2.3/users?inname=<name>&site=stackoverflow`<br>`https://www.reddit.com/user/<handle>/about.json` (custom `User-Agent`; may `403` on some IPs) | Key-free JSON (`A2`) |
| **Email Avatar Hash** | `https://gravatar.com/<md5_or_sha256_of_lowercase_trimmed_email>.json` | Key-free JSON (`A2`): returns linked profile/accounts if public |
| **Academic & Research Personas** | `https://pub.orcid.org/v3.0/search/?q=<query>` (`Accept: application/json`)<br>`https://api.openalex.org/authors?search=<name>` | Key-free JSON (`A2`/`A4`): affiliations, works, co-authors |
| **Username URL Catalog** | `https://raw.githubusercontent.com/WebBreacher/WhatsMyName/main/wmn-data.json` | Maintained open JSON dataset of platform profile URL patterns |
| **WordPress Author / Site Search** | `https://<domain>/wp-json/wp/v2/users`, `/wp-json/wp/v2/posts?search=<term>` | Key-free JSON (`A2`) on open WordPress sites |

**High-signal search-engine operators (combine with a high-entropy anchor):**
- `site:linkedin.com/in "<name>" "<org_or_city>"`, `site:x.com "<handle>"`, `"<exact_email>"`, `filetype:pdf "<name>" "<org>"`, `inurl:<handle> -site:<noisy_domain>`.

**Local CLI tools to leverage when installed in the environment:**
- `maigret`, `sherlock`, `holehe`, `ghunt`, `whatsmyname`, `gpg` (inspecting fetched `.asc` keys).
