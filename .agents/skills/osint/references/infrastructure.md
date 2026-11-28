# Infrastructure Module (Archetype: Structural / Technical)

Load this module when the seed or pivot involves domains, subdomains, DNS,
RDAP/WHOIS, IP addresses, ASNs, TLS certificates, HTTP/web surfaces, tracking
identifiers, public code repositories, or historical web infrastructure.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Apex domain (`example.org`), subdomain, URL, IPv4/IPv6,
ASN (`AS13335`), TLS certificate fingerprint/SAN, analytics/verification ID,
public GitHub/GitLab organization, or web archive URL.

**Core questions answered:**
- Who controls or operates this asset (registrant, hosting provider, ASN, org)?
- What is the asset's public footprint (subdomains, mail/auth services, related domains, public repos)?
- What technologies, third-party SaaS dependencies, and trust boundaries are observable passively?
- How has the infrastructure evolved over time (ownership, hosting, content changes)?

---

## 2. Passive Collection and Analysis Sequence

Work **summary-first** and **passive-first** (no intrusive port scanning,
brute-forcing, or vulnerability probing unless explicitly authorized).

### Step 1 — Identity & Registration (`A1`)
- **RDAP / WHOIS:** Query registrar, registration/update/expiration timestamps,
  domain status flags (`clientTransferProhibited`, etc.), authoritative
  nameservers (`NS`), and registrant fields.
  - Follow `rel="related"` registrar RDAP links when TLD registry RDAP is thin
    (omits registrant/contact blocks). Note whether registrant fields are
    privacy-redacted; never mistake a privacy proxy company for the real owner.
- **DNS Apex Records:** Collect `A`, `AAAA`, `CNAME`, `NS`, `SOA`, `MX`, `TXT`,
  `CAA` (permitted CAs), and `DS` (DNSSEC status).
  - Inspect `TXT` carefully: `SPF` (`v=spf1`), `DMARC` (`_dmarc.<domain>`),
    `_atproto.<domain>` (Bluesky/ATProto DNS ownership), and third-party
    domain-verification tokens (`google-site-verification`,
    `atlassian-domain-verification`, `apple-domain-verification`, `MS=`,
    `bw=`, `github-domain-verification`, `stripe-verification`, etc.) directly
    expose SaaS stack and vendor relationships (`A1`).
  - Inspect `SOA` RNAME (hostmaster email) and primary NS for operator clues.

### Step 2 — Certificate & Subdomain Footprint (`A1` / `A3`)
- **Certificate Transparency (CT) Logs** (e.g., `crt.sh`, Censys/Merklemap
  public CT queries): Enumerate issued certs, Subject Alternative Names
  (SANs), issuers (Let's Encrypt, DigiCert, Cloudflare), and validity periods.
  - **Summary-first rule:** Large domains return thousands of CT entries.
    Deduplicate unique hostnames, group by functional prefix (`mail.`, `api.`,
    `dev.`, `docs.`, `status.`, `auth.`), and report counts + date range
    before drilling into specific entries.
  - Check **multi-domain SANs**: shared SAN certificates can reveal sister
    domains—*but* verify the cert is not a shared CDN/SaaS universal cert
    (e.g., `sni.cloudflaressl.com`, Fastly, Shopify, Squarespace).

### Step 3 — Network & Hosting Classification (`A1` / `A4`)
- Map resolved `A`/`AAAA` and `MX` IPs to **ASN, RIR allocation (ARIN/RIPE/APNIC),
  and reverse DNS (PTR)**.
- **Classify hosting tier immediately:**
  1. Dedicated / org-owned ASN (strong attribution signal)
  2. Cloud / VPS provider (AWS, GCP, Azure, Hetzner, DigitalOcean — weak IP
     co-location signal; IPs are recycled/shared)
  3. CDN / Reverse proxy / PaaS (Cloudflare, Fastly, Akamai, Vercel, Netlify,
     GitHub Pages — **zero** IP co-location attribution value)

### Step 4 — Public Web Surface & Content Metadata (`A2`)
- Fetch main page and standard public metadata paths passively:
  - HTTP response headers (`Server`, `Via`, `X-Powered-By`, CSP
    `Content-Security-Policy` & `Content-Security-Policy-Report-Only`
    allowed domains and `report-uri` collectors, HSTS, redirect chains
    `HTTP → HTTPS`, apex vs. `www`).
  - Standard well-known files: `/robots.txt`, `/sitemap.xml`,
    `/.well-known/security.txt`, `/humans.txt`, `/.well-known/assetlinks.json`,
    `/.well-known/apple-app-site-association`, `/.well-known/webfinger`,
    `/.well-known/did.json`.
  - Legal/imprint pages (`/about`, `/privacy`, `/terms`, `/legal`, `/impressum`,
    `/contact`) — often name the exact legal corporate entity, registration
    number, physical address, and DPO/legal contact email (`A2`).
  - Client-side identifiers: embedded outbound links (GitHub, social profiles),
    analytics/tag IDs (`G-`, `GTM-`, `UA-`, `ca-pub-`), custom JS asset hosts,
    and favicon hash.

### Step 5 — Public Code, Package & Historical Footprint (`A2` / `A3`)
- **Code & packages:** Search public GitHub/GitLab organizations linked from
  the site or verified against the domain; inspect public org metadata,
  verified domain badges, repo contributors, `SECURITY.md`, and public package
  registries (npm, PyPI, Docker Hub).
- **Historical archives:** Check Wayback Machine / CDX index for earliest
  captures, historical branding/entity names, old subdomains, and removed
  contact/legal pages (`A3`). Never report archived state as current live state.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `infrastructure` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| `security.txt`, `SOA` email, privacy contact, commit email | Email / handle / person | [selectors-and-people.md](selectors-and-people.md) |
| Legal entity name, registration ID, physical address on `/legal` or EV/OV cert | Company filings / corporate structure | [organizations.md](organizations.md) |
| Unique custom analytics/AdSense ID, unique non-CDN SAN domain, unique custom nameserver | Co-operated sister domains | `infrastructure.md` (same module, bounded depth) |
| Embedded images, PDFs (annual reports, whitepapers), campus/office photos | Document metadata / visual location | [media-and-location.md](media-and-location.md) |
| Historical domain redirect or prior branding in Wayback Machine | Ownership transfer / prior identity | [archives-historical.md](archives-historical.md) / [pivot-and-workflows.md](pivot-and-workflows.md) |
| Non-CDN origin IP, exposed service banner, or leaked secret/config | Passive ports/CPE/CVE/KEV & breach metadata | [breaches-and-exposure.md](breaches-and-exposure.md) |

---

## 4. Common Traps and False Positives

- **CDN / Shared Hosting Conflation:** Attributing unrelated domains hosted on
  Cloudflare, CloudFront, GitHub Pages, or shared cPanel IPs to the target.
- **Universal SaaS Certificates:** Treating a multi-tenant CDN SAN certificate
  as proof of common ownership across listed domains.
- **Expired / Recycled Domains & IPs:** Assuming a 2018 Wayback snapshot or
  historical DNS record belongs to the current registrant without checking
  registration/transfer continuity.
- **Wildcard DNS (`*.example.org`):** Automated subdomain checks returning
  false positives for nonexistent hosts because a wildcard record resolves
  everything.
- **Third-Party TXT Records Misread as Self-Hosted:** A `google-site-verification`
  or `spf include:spf.protection.outlook.com` shows SaaS usage/verification,
  not necessarily active mail hosting on every included provider.
- **Unverified Self-Signed or Leaf Cert Text:** Anyone can issue a self-signed
  certificate claiming any Organization (`O=`) field; check the CA and chain.
- **CT Aggregator Lag & Wildcard Blind Spots:** Public CT aggregators (e.g.,
  `crt.sh`) can lag weeks behind live certificate issuance or return HTTP 502;
  furthermore, subdomains covered exclusively by wildcard certs (`*.example.org`)
  do not appear individually in CT logs. Cross-check live TLS and treat CT
  coverage as `Partial`.
- **Edge/WAF Connection Close ≠ Confirmed `404`:** Some PaaS/WAF edges abruptly
  close TCP connections on missing `/.well-known/*` paths rather than returning
  `HTTP 404`; log as `Partial / Connection Closed`, not confirmed absence.

---

## 5. Access-Wall and Dead-End Fallbacks

- **RDAP/WHOIS redacted:** Pivot to CT logs (`crt.sh`), DNS `TXT`/`MX`/`SOA`,
  live `/legal` & `security.txt`, linked GitHub orgs, and pre-redaction
  Wayback snapshots.
- **Origin hidden behind CDN:** Inspect `MX`/SPF ranges, unproxied subdomains
  from CT logs (`mail.`, `direct.`, `origin.`, `vpn.`), `NS` infrastructure,
  and application-layer links rather than IP addresses.
- **Live site returns 403/WAF/CAPTCHA or 404:** Do not bypass WAF/CAPTCHA.
  Inspect DNS + RDAP + CT logs + Wayback Machine + search-engine cached/indexed
  pages (`site:example.org`) + linked third-party repositories.
- **CT logs unavailable (`crt.sh` HTTP 502) or too noisy (>1,000 certs):** Fall
  back to an alternative passive CT feed (e.g., CertSpotter API) plus a direct
  passive TLS handshake on port 443. For large sets, filter by unique CN/SAN
  names, sort by recency, group by functional prefix, and mark `Partial` coverage.

---

## 6. Verification Checklist

Before finalizing infrastructure claims:
- [ ] Are live protocol facts (`A1`) separated from archived snapshots (`A3`) and aggregator summaries (`A4`)?
- [ ] Did every IP/hosting attribution check whether the IP belongs to a CDN, cloud, or shared SaaS provider?
- [ ] Are multi-domain ownership claims backed by at least one *Strong Technical/Bidirectional* or *Corroborated Multi-Anchor* tie (not shared CDN/IP)?
- [ ] Are redacted WHOIS fields, WAF blocks, or truncated CT queries explicitly marked `Blocked`/`Partial` rather than treated as absence?

---

## 7. Open Sources, APIs, and Tools Toolbox

Use these direct endpoints and tools to expand coverage without waiting on
generic web search (all HTTP endpoints verified passive unless noted):

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **DNS over HTTPS** | `https://dns.google/resolve?name=<host>&type=<RR>`<br>`https://cloudflare-dns.com/dns-query?name=<host>&type=<RR>` (`Accept: application/dns-json`) | Key-free (`A1`) |
| **RDAP (Domain / IP / ASN)** | `https://rdap.org/domain/<domain>`, `https://rdap.org/ip/<ip>`, `https://rdap.org/autnum/<asn>` | Key-free (`A1`); follow `rel="related"` for thin TLDs |
| **Certificate Transparency** | `https://crt.sh/?q=%25.<domain>&output=json`<br>`https://api.certspotter.com/v1/issuances?domain=<domain>&include_subdomains=true&expand=dns_names` | Key-free (`A1`/`A3`); CertSpotter caps unauth results |
| **IP Ports, CPEs & CVEs** | `https://internetdb.shodan.io/<ip>` | Key-free JSON (`A4`): open ports, hostnames, CPEs, vulns |
| **Web Scan Summaries** | `https://urlscan.io/api/v1/search/?q=domain:<domain>` | Key-free search (`A4`): ~30-day scan summaries (IPs, ASNs, titles, screenshots); `/result/<uuid>/` needs API key (`403` unauth) |
| **Passive Subdomain Hosts** | `https://api.hackertarget.com/hostsearch/?q=<domain>`<br>`https://otx.alienvault.com/api/v1/indicators/domain/<domain>/passive_dns` | HackerTarget key-free (daily quota); OTX often needs free key (`429` unauth) |
| **ASN / RIR / Peering** | `https://stat.ripe.net/data/network-info/data.json?resource=<ip>`<br>`https://www.peeringdb.com/api/net?asn=<asn>` | Key-free (`A1` RIPEstat / `A2` PeeringDB) |
| **Public Code & Packages** | `https://api.github.com/orgs/<org>`, `https://grep.app`<br>`https://registry.npmjs.org/<pkg>/latest`, `https://pypi.org/pypi/<pkg>/json`<br>`https://crates.io/api/v1/crates/<pkg>` (custom `User-Agent`), `https://hub.docker.com/v2/namespaces/<ns>/repositories/<repo>` | Key-free JSON (`A2`) |

**Local CLI tools to leverage when installed in the environment:**
- *Passive / protocol:* `dig`, `nslookup` / `Resolve-DnsName`, `whois`, `openssl s_client -connect <host>:443 -servername <host>`, `curl -sSLI`, `subfinder`, `amass enum -passive`, `gau` / `waybackurls`.
- *Active / authorized scope only:* `httpx`, `whatweb`, `wafw00f`, `nmap`, `nuclei`.
