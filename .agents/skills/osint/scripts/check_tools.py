#!/usr/bin/env python3
"""Zero-dependency OSINT local CLI & Python library readiness probe (read-only; installs nothing)."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class ToolSpec:
    name: str
    family: str
    tier: int  # 1 = high-ROI essential, 2 = power-up, 3 = specialized / active
    mode: str  # "passive" | "target-touching" | "local-only"
    binaries: tuple[str, ...]
    purpose: str
    version_args: tuple[str, ...] = ("--version",)


TOOLS: tuple[ToolSpec, ...] = (
    # Core / standard protocol
    ToolSpec("curl", "core", 1, "passive", ("curl", "curl.exe"), "HTTP/API fetching and raw header inspection", ("--version",)),
    ToolSpec("dig", "core", 1, "passive", ("dig",), "Authoritative DNS record queries", ("-v",)),
    ToolSpec("whois", "core", 1, "passive", ("whois",), "Legacy WHOIS queries for non-RDAP TLDs", ("--version",)),
    ToolSpec("openssl", "core", 1, "passive", ("openssl",), "Direct TLS certificate & SAN inspection", ("version",)),
    ToolSpec("git", "core", 1, "local-only", ("git",), "Repository & commit history inspection", ("--version",)),
    # Infrastructure
    ToolSpec("subfinder", "infrastructure", 1, "passive", ("subfinder",), "Fast passive subdomain enumeration across multi-source APIs", ("-version",)),
    ToolSpec("dnsx", "infrastructure", 2, "passive", ("dnsx",), "Bulk DNS resolution and record extraction (JSON)", ("-version",)),
    ToolSpec("httpx", "infrastructure", 2, "target-touching", ("httpx",), "Fast HTTP probing, tech/CDN detection, titles & status codes", ("-version",)),
    ToolSpec("amass", "infrastructure", 3, "passive", ("amass",), "Deep ASN, subdomain & infrastructure graph mapping", ("-version",)),
    ToolSpec("whatweb", "infrastructure", 3, "target-touching", ("whatweb",), "Web stack & CMS fingerprinting", ("--version",)),
    ToolSpec("nuclei", "infrastructure", 3, "target-touching", ("nuclei",), "Template-based exposure & technology checks (authorized scope)", ("-version",)),
    ToolSpec("nmap", "infrastructure", 3, "target-touching", ("nmap",), "Port and service discovery (authorized active scope only)", ("--version",)),
    ToolSpec("theHarvester", "infrastructure", 3, "passive", ("theHarvester", "theharvester"), "Multi-source passive email, host & subdomain collector", ("--version",)),
    # Selectors & People
    ToolSpec("maigret", "selectors", 1, "passive", ("maigret",), "Cross-platform username dossier & tag extraction (JSON)", ("--version",)),
    ToolSpec("sherlock", "selectors", 2, "passive", ("sherlock",), "Cross-platform username presence lookup", ("--version",)),
    ToolSpec("holehe", "selectors", 2, "target-touching", ("holehe",), "Email account registration checks across web platforms", ("--help",)),
    ToolSpec("ghunt", "selectors", 2, "passive", ("ghunt",), "Google account/Gaia OSINT (requires user-configured session)", ("--help",)),
    ToolSpec("gpg", "selectors", 2, "local-only", ("gpg",), "Inspect downloaded PGP public keys and UIDs locally", ("--version",)),
    # Media, Documents & Location
    ToolSpec("exiftool", "media", 1, "local-only", ("exiftool",), "Deep EXIF/XMP/IPTC/PDF/Office metadata extraction (JSON)", ("-ver",)),
    ToolSpec("ffmpeg", "media", 1, "local-only", ("ffmpeg",), "Video keyframe extraction and audio splitting", ("-version",)),
    ToolSpec("ffprobe", "media", 1, "local-only", ("ffprobe",), "Structured video/audio container & stream metadata (JSON)", ("-version",)),
    ToolSpec("yt-dlp", "media", 1, "passive", ("yt-dlp",), "Video platform metadata JSON & media download", ("--version",)),
    ToolSpec("tesseract", "media", 2, "local-only", ("tesseract",), "Offline OCR for signs, documents & scanned registry PDFs", ("--version",)),
    ToolSpec("pdftotext", "media", 2, "local-only", ("pdftotext",), "Fast text extraction from digital PDFs (Poppler)", ("-v",)),
    ToolSpec("pdfinfo", "media", 2, "local-only", ("pdfinfo",), "PDF document properties & creator metadata (Poppler)", ("-v",)),
    ToolSpec("zbarimg", "media", 3, "local-only", ("zbarimg",), "Offline QR code and barcode decoding from images", ("--version",)),
    # Archives & Historical
    ToolSpec("gau", "archives", 2, "passive", ("gau",), "Fetch historical URLs from Wayback, Common Crawl, URLScan & OTX", ("--version",)),
    ToolSpec("waybackurls", "archives", 2, "passive", ("waybackurls",), "Enumerate archived URLs for a domain from Wayback Machine", ("--help",)),
)

PYTHON_LIBS: tuple[tuple[str, str, str], ...] = (
    ("PIL", "media", "Pillow — image cropping, zooming, flipping & pixel inspection"),
    ("pypdf", "organizations", "pypdf — digital statutory PDF text & metadata extraction"),
    ("dns", "infrastructure", "dnspython — programmatic DNS queries"),
    ("cryptography", "infrastructure", "cryptography — X.509 TLS certificate parsing"),
)

VALID_FAMILIES = ("core", "infrastructure", "selectors", "media", "organizations", "archives", "breaches", "academic", "transport")
FAMILY_ALIASES: dict[str, tuple[str, ...]] = {
    "breaches": ("core", "infrastructure"),
    "academic": ("core", "organizations", "media"),
    "transport": ("core",),
}


def build_search_path() -> str:
    """Combine process PATH with live Windows Registry PATH so newly installed CLIs are found without shell restart."""
    parts = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    if sys.platform == "win32":
        try:
            import winreg

            for root, subkey in (
                (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
                (winreg.HKEY_CURRENT_USER, r"Environment"),
            ):
                try:
                    with winreg.OpenKey(root, subkey) as key:
                        val, _ = winreg.QueryValueEx(key, "Path")
                        for entry in str(val).split(os.pathsep):
                            expanded = os.path.expandvars(entry.strip())
                            if expanded:
                                parts.append(expanded)
                except OSError:
                    continue
        except Exception:
            pass
    seen: set[str] = set()
    deduped: list[str] = []
    for p in parts:
        key = os.path.normcase(os.path.normpath(p))
        if key not in seen:
            seen.add(key)
            deduped.append(p)
    return os.pathsep.join(deduped)


def is_python_httpx_shim(binary_path: str) -> bool:
    """Reject Python's httpx library CLI shim, which collides with ProjectDiscovery httpx."""
    low = os.path.normcase(binary_path)
    if ("python" in low or "venv" in low or "conda" in low) and (
        f"{os.sep}scripts{os.sep}" in low or f"{os.sep}bin{os.sep}" in low
    ):
        return True
    return False


def find_binary(spec: ToolSpec, search_path: str) -> str | None:
    for candidate in spec.binaries:
        found = shutil.which(candidate, path=search_path)
        if not found:
            continue
        if spec.name == "httpx" and is_python_httpx_shim(found):
            # Search remaining PATH entries after skipping Python's Scripts/bin shim
            filtered = os.pathsep.join(
                p for p in search_path.split(os.pathsep)
                if os.path.normcase(os.path.dirname(found)) != os.path.normcase(os.path.normpath(p))
            )
            found = shutil.which(candidate, path=filtered)
            if not found or is_python_httpx_shim(found):
                continue
        return found
    return None


def probe_version(binary_path: str, version_args: tuple[str, ...]) -> str | None:
    try:
        proc = subprocess.run(
            [binary_path, *version_args],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        out = (proc.stdout or proc.stderr or "").strip().splitlines()
        return out[0][:100] if out else None
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check installed optional local OSINT CLIs and Python libraries (read-only)."
    )
    parser.add_argument(
        "--family",
        choices=VALID_FAMILIES,
        help="Filter probe to one tool family (always includes 'core' when omitted).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact machine-readable JSON for agent tool discovery.",
    )
    parser.add_argument(
        "--versions",
        action="store_true",
        help="Run a quick version command on each found binary (slower).",
    )
    args = parser.parse_args()

    allowed_families = FAMILY_ALIASES.get(args.family, (args.family,)) if args.family else None
    selected_tools = [t for t in TOOLS if allowed_families is None or t.family in allowed_families]
    selected_libs = [lib for lib in PYTHON_LIBS if allowed_families is None or lib[1] in allowed_families]

    search_path = build_search_path()
    available: list[dict[str, object]] = []
    missing: list[dict[str, object]] = []

    for spec in selected_tools:
        found_path = find_binary(spec, search_path)
        if found_path:
            entry: dict[str, object] = {
                "name": spec.name,
                "family": spec.family,
                "tier": spec.tier,
                "mode": spec.mode,
                "path": found_path,
                "purpose": spec.purpose,
            }
            if args.versions:
                entry["version"] = probe_version(found_path, spec.version_args)
            available.append(entry)
        else:
            missing.append(
                {
                    "name": spec.name,
                    "family": spec.family,
                    "tier": spec.tier,
                    "mode": spec.mode,
                    "purpose": spec.purpose,
                }
            )

    py_available: list[dict[str, str]] = []
    py_missing: list[dict[str, str]] = []
    for mod, family, desc in selected_libs:
        target = py_available if importlib.util.find_spec(mod) is not None else py_missing
        target.append({"module": mod, "family": family, "purpose": desc})

    payload = {
        "host_os": platform.system(),
        "python": platform.python_version(),
        "family_filter": args.family or "all",
        "installed_cli": available,
        "missing_cli": missing,
        "installed_python_libs": py_available,
        "missing_python_libs": py_missing,
    }

    if args.as_json:
        print(json.dumps(payload, indent=2))
        return 0

    print(f"OSINT Local Tool Readiness ({payload['host_os']} | Python {payload['python']} | filter={payload['family_filter']})")
    print(f"\nInstalled CLIs ({len(available)}):")
    for item in available:
        ver = f" [{item['version']}]" if item.get("version") else ""
        print(f"  [OK] {item['name']:14s} ({item['family']}, tier {item['tier']}, {item['mode']}) -> {item['path']}{ver}")

    print(f"\nMissing Optional CLIs ({len(missing)}):")
    for item in missing:
        print(f"  [--] {item['name']:14s} ({item['family']}, tier {item['tier']}, {item['mode']}) — {item['purpose']}")

    print(f"\nPython Libraries: {len(py_available)} installed ({', '.join(x['module'] for x in py_available) or 'none'}), "
          f"{len(py_missing)} optional missing ({', '.join(x['module'] for x in py_missing) or 'none'})")
    print("\nNote: Missing local CLIs never block this skill; use the open API / Python fallbacks in references/*.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
