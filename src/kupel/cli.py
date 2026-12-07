"""Command-line interface for Kupel (zero external dependencies)."""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import sys
from pathlib import Path

from . import REPO_URL, WEBSITE_URL, __version__, get_skill_dir


def _cmd_init(args: argparse.Namespace) -> int:
    src = get_skill_dir()
    base = Path.home() if args.global_install else Path(args.dir).resolve()
    dest = base / ".agents" / "skills" / "osint"

    if dest.exists() and not args.force:
        print(
            f"Kupel skill already exists at: {dest}\n"
            "Pass --force to overwrite.",
            file=sys.stderr,
        )
        return 1

    if dest.exists():
        shutil.rmtree(dest)

    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        src,
        dest,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
    )

    file_count = sum(1 for p in dest.rglob("*") if p.is_file())
    scope = "global" if args.global_install else "project"
    print(f"Installed Kupel OSINT skill v{__version__} ({scope}, {file_count} files):")
    print(f"  {dest}")
    print("\nNext steps:")
    print("  1. Check optional local OSINT CLIs:  kupel check")
    print(f"  2. Browse playbooks & live assays:   {WEBSITE_URL}")
    return 0


def _cmd_check(passthrough: list[str]) -> int:
    script_path = get_skill_dir() / "scripts" / "check_tools.py"
    if not script_path.is_file():
        print(f"Tool probe not found at: {script_path}", file=sys.stderr)
        return 1

    spec = importlib.util.spec_from_file_location("_kupel_check_tools", script_path)
    if spec is None or spec.loader is None:
        print("Failed to load check_tools.py", file=sys.stderr)
        return 1

    module = importlib.util.module_from_spec(spec)
    sys.modules["_kupel_check_tools"] = module
    spec.loader.exec_module(module)

    prev_argv = sys.argv
    try:
        sys.argv = ["kupel check", *passthrough]
        return int(module.main())
    finally:
        sys.argv = prev_argv


def _cmd_info(_args: argparse.Namespace) -> int:
    skill_dir = get_skill_dir()
    refs_dir = skill_dir / "references"
    refs = sorted(p.name for p in refs_dir.glob("*.md")) if refs_dir.is_dir() else []

    print(f"Kupel v{__version__} — Focus-Agnostic OSINT Investigation Skill for AI Agents")
    print(f"Website:   {WEBSITE_URL}")
    print(f"GitHub:    {REPO_URL}")
    print(f"Skill dir: {skill_dir}")
    print(f"Modules ({len(refs)} reference files):")
    for name in refs:
        print(f"  - {name}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kupel",
        description=(
            "Kupel — Focus-agnostic OSINT investigation skill and CLI for AI agents "
            f"({WEBSITE_URL})."
        ),
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"kupel {__version__}",
    )

    sub = parser.add_subparsers(dest="command", metavar="<command>")

    p_init = sub.add_parser(
        "init",
        help="Install the Kupel OSINT skill into .agents/skills/osint/",
    )
    p_init.add_argument(
        "--dir",
        default=".",
        help="Target workspace directory (default: current directory)",
    )
    p_init.add_argument(
        "-g",
        "--global",
        dest="global_install",
        action="store_true",
        help="Install globally into ~/.agents/skills/osint/",
    )
    p_init.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="Overwrite an existing .agents/skills/osint/ installation",
    )

    sub.add_parser(
        "check",
        help="Run the read-only local OSINT CLI & Python library readiness probe",
        add_help=False,
    )

    sub.add_parser(
        "info",
        help="Show Kupel version, bundled skill location, and included modules",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    raw = list(sys.argv[1:] if argv is None else argv)

    if raw and raw[0] == "check":
        return _cmd_check(raw[1:])

    parser = build_parser()
    args = parser.parse_args(raw)

    if args.command == "init":
        return _cmd_init(args)
    if args.command == "info":
        return _cmd_info(args)

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
