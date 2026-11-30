# Optional Local Tools Playbook (Bring-Your-Own-Tools)

Load this reference when checking or invoking installed local OSINT CLI tools.
Local tools are **strictly optional accelerators**: if a binary is installed,
prefer it over writing brittle ad-hoc scrapers; if absent, never stop or
install software unprompted—switch immediately to the open API / Python
fallbacks listed in each module's `§7 Toolbox`.

---

## 1. Fast Discovery First (One Call, Zero Guessing)

Before guessing whether tools exist on `PATH`, run the zero-dependency probe:

```bash
python .agents/skills/osint/scripts/check_tools.py --json
# Or scope to one family (core | infrastructure | selectors | media | organizations | archives | breaches | academic | transport):
python .agents/skills/osint/scripts/check_tools.py --family infrastructure --json
```

Read `installed_cli` and `installed_python_libs`, then invoke installed tools
via the exact `path` returned by `check_tools.py` (on Windows, `check_tools.py`
reads the live Registry `PATH` so newly installed WinGet/pip binaries are found
even before restarting a shell) using the non-interactive flags below.

---

## 2. Non-Interactive CLI Invocation Recipes (By Family)

Always use quiet/JSON/timeout flags so CLI output stays clean, parseable, and
context-efficient (summary-first for large outputs!).

### Infrastructure (`infrastructure.md`)
| Tool | Mode | Clean Non-Interactive Command | API Fallback When Missing |
| :--- | :--- | :--- | :--- |
| **`subfinder`** | Passive | `subfinder -d <domain> -silent -json` | `crt.sh` + CertSpotter + HackerTarget |
| **`dnsx`** | Passive | `echo <domain> \| dnsx -a -aaaa -mx -txt -ns -caa -resp -silent -json` | `dns.google/resolve` / `Resolve-DnsName` |
| **`amass`** | Passive | `amass enum -passive -d <domain> -nocolor` *(bound runtime with timeout)* | `crt.sh` + RIPEstat + HackerTarget |
| **`theHarvester`** | Passive | `theHarvester -d <domain> -b crtsh,rapiddns,urlscan -f out` | Direct `crt.sh` + URLScan + `search_web` |
| **`openssl`** | Passive | `openssl s_client -connect <host>:443 -servername <host> </dev/null 2>/dev/null \| openssl x509 -noout -subject -issuer -dates -ext subjectAltName` | Python `ssl` socket handshake |
| **`whois`** | Passive | `whois <domain_or_ip>` *(great for non-RDAP ccTLDs like `.pt`, `.tr`)* | `https://rdap.org/<type>/<id>` |
| **`httpx`** | Target-touching | `echo <host> \| httpx -silent -json -title -status-code -tech-detect -cdn -location` | Passive `curl -sSLI` + URLScan |
| **`whatweb`** | Target-touching | `whatweb --log-json=- <url>` | Passive HTTP headers + HTML inspection |
| **`nuclei`** | Target-touching *(authorized scope)* | `nuclei -u <url> -tags tech,exposure -silent -jsonl` | Shodan InternetDB (`internetdb.shodan.io`) |
| **`nmap`** | Target-touching *(authorized scope)* | `nmap -sV -Pn --top-ports 100 -oX - <ip>` | Shodan InternetDB (`internetdb.shodan.io`) |

### Selectors & People (`selectors-and-people.md`)
| Tool | Mode | Clean Non-Interactive Command | API Fallback When Missing |
| :--- | :--- | :--- | :--- |
| **`maigret`** | Passive | `maigret <username> --json simple --no-progressbar --timeout 10 --top-sites 100` | GitHub/GitLab/Bluesky/Mastodon/HN/Keybase APIs + `WhatsMyName` JSON |
| **`sherlock`** | Passive | `sherlock <username> --print-found --timeout 10 --no-txt` | Direct platform APIs + targeted `site:` search |
| **`holehe`** | Target-touching *(password-reset/login probes)* | `holehe <email> --only-used --no-color` *(use only within authorized scope)* | Gravatar JSON + GitHub `.patch` + OpenPGP HKP + `search_web` |
| **`ghunt`** | Passive *(needs user auth)* | `ghunt email <email> --json out.json` | Public Google-linked profiles & Gravatar |
| **`gpg`** | Local-only | `gpg --show-keys --with-fingerprint <key.asc>` | Parse OpenPGP HKP `options=mr` output |

> **Important:** Cross-platform username scanners (`maigret`, `sherlock`)
> establish **handle existence**, NEVER identity match! Always feed hits through
> the Entity Resolution rules in [epistemics-and-verification.md](epistemics-and-verification.md#4-entity-resolution-framework).

### Media, Documents & Location (`media-and-location.md` & `organizations.md`)
| Tool | Mode | Clean Non-Interactive Command | API / Python Fallback When Missing |
| :--- | :--- | :--- | :--- |
| **`exiftool`** | Local-only | `exiftool -j -G1 -a -u <file>` *(returns full JSON with group names & unknown tags)* | Python PNG/JPEG/PDF header parsing (`PIL`/`pypdf`) |
| **`ffprobe`** | Local-only | `ffprobe -v quiet -print_format json -show_format -show_streams <video>` | Container byte inspection |
| **`ffmpeg`** | Local-only | `ffmpeg -i <video> -vf "fps=1/5" -q:v 2 frame_%03d.jpg` *(keyframes)* or `ffmpeg -i <video> -vn -q:a 4 audio.mp3` *(raw audio for speech verification)* | Inspect provided still frames |
| **`yt-dlp`** | Passive | `yt-dlp --dump-single-json --skip-download <url>` *(on Windows, pass `--js-runtimes node` when YouTube EJS requires JS and `--ffmpeg-location <ffmpeg_dir>` for merging; inspect `sb0` storyboard sheets in JSON before downloading long videos)* | YouTube oEmbed + `i.ytimg.com` thumbnails |
| **`pdftotext` / `pdfinfo`** | Local-only | `pdfinfo <file.pdf>` and `pdftotext <file.pdf> -` | Python `pypdf` |
| **`tesseract`** | Local-only | `tesseract <image_or_scan.png> stdout -l eng` *(great for scanned company-registry PDFs & street signs)* | Multimodal visual inspection (`read_file`) |
| **`zbarimg`** | Local-only | `zbarimg --quiet <image>` *(decode QR/barcodes)* | Python / visual crop |

### Archives & Historical (`archives-historical.md`)
| Tool | Mode | Clean Non-Interactive Command | API Fallback When Missing |
| :--- | :--- | :--- | :--- |
| **`gau`** | Passive | `gau --subs --providers wayback,commoncrawl,urlscan <domain>` *(pipe to `head` / summarize counts first!)* | Direct Wayback CDX + Common Crawl + URLScan APIs |
| **`waybackurls`** | Passive | `echo <domain> \| waybackurls` *(summarize paths & counts before reading)* | Direct Wayback CDX API (`collapse=digest`) |

---

## 3. Mode Awareness & Output Hygiene

- **Separate 3 execution modes:**
  1. `local-only` (`exiftool`, `ffprobe`, `ffmpeg`, `tesseract`, `pdftotext`, `gpg`, `zbarimg`): zero network traffic — always safe to run immediately on local artifacts.
  2. `passive` (`subfinder`, `amass -passive`, `gau`, `waybackurls`, `yt-dlp --dump-single-json`, `whois`, `dig`, `maigret`): queries third-party open indexes/public profiles without scanning target infrastructure.
  3. `target-touching` (`httpx`, `whatweb`, `nmap`, `nuclei`, `holehe`): sends direct requests or login/reset probes to target systems — match the user's stated scope before running.
- **Keep large CLI outputs out of raw context:** Pipe high-volume outputs (`subfinder`, `gau`, `amass`) to a file or summarize counts/prefixes first, then cite the exact command and UTC date in the Evidence Ledger (`[E#]`).
- **Windows PowerShell JSON piping caveat:** Piping CLI JSON (`yt-dlp`, `exiftool`) directly into `python -c` in PowerShell can prepend a UTF-8 BOM (`\ufeff`, breaking `json.loads()`) and mangle quotes/`&`; invoke CLIs from Python `subprocess` (or strip `\ufeff`) and prefer small scratch `.py` scripts over complex inline one-liners.
- **Installation guidance for the user:** Never auto-install missing CLIs silently. If a missing tool would meaningfully accelerate the user's task, continue via API fallback and optionally point the user to [docs/LOCAL-TOOLS.md](../../../../docs/LOCAL-TOOLS.md).
