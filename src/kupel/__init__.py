"""Kupel — Focus-agnostic OSINT investigation skill and CLI for AI agents."""

from __future__ import annotations

from pathlib import Path

__version__ = "0.9.2"

WEBSITE_URL = "https://kupel.wtf"
REPO_URL = "https://github.com/Leucosiann/Kupel"


def get_skill_dir() -> Path:
    """Return the path to the bundled OSINT skill directory."""
    pkg_root = Path(__file__).resolve().parent
    bundled = pkg_root / "_skill"
    if (bundled / "SKILL.md").is_file():
        return bundled

    # Editable / source-checkout fallback
    repo_skill = pkg_root.parent.parent / ".agents" / "skills" / "osint"
    if (repo_skill / "SKILL.md").is_file():
        return repo_skill

    raise FileNotFoundError(
        "Could not locate bundled Kupel OSINT skill files (SKILL.md)."
    )
