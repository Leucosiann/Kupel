# Optional Local OSINT Tools Guide (Bring-Your-Own-Tools)

This skill works out of the box with **zero mandatory tool installs** (using live-verified public APIs and standard OS utilities). However, installing battle-tested local OSINT CLIs significantly speeds up bulk subdomain discovery, cross-platform handle lookup, video/EXIF forensics, and scanned-PDF OCR—without reinventing the wheel.

> **Principle (Bring-Your-Own-Tools):** The skill never installs software automatically. Install only the tiers you actually want, and verify readiness anytime with one command:
>
> ```bash
> python .agents/skills/osint/scripts/check_tools.py
> ```

---

## Tier 1 — High-ROI Essentials (5 Tools Covering ~80% of Local Speedups)

| Tool | What It Unlocks | Windows (`winget` / `pipx` / `go`) | macOS (`brew` / `pipx` / `go`) | Linux (`apt` / `pipx` / `go`) |
| :--- | :--- | :--- | :--- | :--- |
| **`exiftool`** | Deep EXIF/XMP/IPTC/PDF/Office metadata JSON | `winget install OliverBetz.ExifTool` | `brew install exiftool` | `sudo apt install libimage-exiftool-perl` |
| **`ffmpeg` / `ffprobe`** | Video keyframe extraction & stream/container metadata | `winget install Gyan.FFmpeg` | `brew install ffmpeg` | `sudo apt install ffmpeg` |
| **`yt-dlp`** | Video/social metadata JSON (`--dump-single-json`) without downloading | `winget install yt-dlp.yt-dlp` *(or `pipx install yt-dlp`)* | `brew install yt-dlp` | `pipx install yt-dlp` |
| **`subfinder`** | Fast passive multi-source subdomain discovery | `go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest` | `brew install subfinder` | `go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest` |
| **`maigret`** | Cross-platform username dossier & JSON profile tags | `pipx install maigret` | `pipx install maigret` | `pipx install maigret` |

---

## Tier 2 — Deep Technical, Archival & Document Power-Ups

| Tool | Family | What It Unlocks | Install Command |
| :--- | :--- | :--- | :--- |
| **`dnsx`** | `infrastructure` | Bulk DNS record enumeration (JSON) | `go install -v github.com/projectdiscovery/dnsx/cmd/dnsx@latest` |
| **`httpx`** | `infrastructure` | Bulk HTTP status, title, tech & CDN detection | `go install -v github.com/projectdiscovery/httpx/cmd/httpx@latest` |
| **`gau`** | `archives` | Historical URLs from Wayback, Common Crawl, URLScan & OTX | `go install github.com/lc/gau/v2/cmd/gau@latest` |
| **`waybackurls`** | `archives` | Fast Wayback URL listing per domain | `go install github.com/tomnomnom/waybackurls@latest` |
| **`sherlock`** | `selectors` | Fast cross-platform username check | `pipx install sherlock-project` |
| **`holehe`** | `selectors` | Email registration checks *(target-touching)* | `pipx install holehe` |
| **`tesseract`** | `media` / `organizations` | Offline OCR for scanned company-registry PDFs & street signs | Windows: `winget install UB-Mannheim.TesseractOCR` · macOS: `brew install tesseract` · Linux: `sudo apt install tesseract-ocr` |
| **`poppler`** (`pdftotext`, `pdfinfo`) | `media` / `organizations` | Fast CLI PDF text & property extraction | Windows: `winget install oschwartz10612.Poppler` · macOS: `brew install poppler` · Linux: `sudo apt install poppler-utils` |

---

## Tier 3 — Specialized & Authorized-Scope Tools

- **`amass`** (`infrastructure`): `go install -v github.com/owasp-amass/amass/v4/...@master`
- **`nuclei`** (`infrastructure`, authorized scope): `go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest`
- **`nmap`** (`infrastructure`, authorized active scope): `winget install Insecure.Nmap` / `brew install nmap` / `sudo apt install nmap`
- **`whatweb`** (`infrastructure`): `brew install whatweb` / `sudo apt install whatweb`
- **`theHarvester`** (`infrastructure`): `pipx install theHarvester`
- **`zbar`** (`zbarimg`, offline QR/barcode decoding): `brew install zbar` / `sudo apt install zbar-tools`
- **Optional Python libraries:** `pip install pillow pypdf dnspython cryptography`

---

## Checking Readiness

Run the built-in probe anytime (supports `--family <name>`, `--json`, and `--versions`):

```bash
# Human-readable summary across all families
python .agents/skills/osint/scripts/check_tools.py

# Compact JSON used directly by AI agents
python .agents/skills/osint/scripts/check_tools.py --json

# Check one family only (core | infrastructure | selectors | media | organizations | archives)
python .agents/skills/osint/scripts/check_tools.py --family media --json
```
