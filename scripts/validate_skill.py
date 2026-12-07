#!/usr/bin/env python3
"""Validate OSINT skill frontmatter, relative Markdown links, #heading anchors, and line budgets."""

from __future__ import annotations

import pathlib
import re
import sys


def github_slug(heading: str) -> str:
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def main() -> int:
    ws = pathlib.Path(__file__).resolve().parent.parent
    skill_root = ws / ".agents" / "skills" / "osint"
    ignored = {".git", "target", "dist", "build", "node_modules"}
    md_files = sorted(p for p in ws.rglob("*.md") if not (ignored & set(p.parts)))

    headings: dict[pathlib.Path, set[str]] = {}
    line_counts: dict[pathlib.Path, int] = {}
    skill_lines = 0

    print("=== SKILL FILE LINE COUNTS ===")
    for f in md_files:
        lines = f.read_text(encoding="utf-8").splitlines()
        line_counts[f.resolve()] = len(lines)
        if skill_root in f.parents:
            skill_lines += len(lines)
            print(f"  {f.relative_to(skill_root)} : {len(lines)} lines")
        slugs: set[str] = set()
        in_code = False
        for line in lines:
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            match = re.match(r"^#{1,6}\s+(.+)$", line)
            if match:
                slugs.add(github_slug(match.group(1)))
        headings[f.resolve()] = slugs

    errors: list[str] = []
    checked = 0
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        text_no_code = re.sub(r"```[\s\S]*?```", "", text)
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text_no_code):
            href = match.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            checked += 1
            path_part, anchor = (href.split("#", 1) if "#" in href else (href, None))
            target = (f.parent / path_part).resolve() if path_part else f.resolve()
            if not target.exists():
                errors.append(f"MISSING FILE in {f.relative_to(ws)}: {href}")
            elif anchor:
                line_match = re.match(r"^L(\d+)(?:-L(\d+))?$", anchor)
                if line_match:
                    end_line = int(line_match.group(2) or line_match.group(1))
                    if end_line > line_counts[target]:
                        errors.append(
                            f"LINE RANGE OUT OF BOUNDS in {f.relative_to(ws)}: {href} (max {line_counts[target]})"
                        )
                elif anchor not in headings.get(target, set()):
                    errors.append(f"BROKEN ANCHOR in {f.relative_to(ws)}: {href}")

    skill_md = skill_root / "SKILL.md"
    skill_text = skill_md.read_text(encoding="utf-8")
    fm = re.match(r"^---\n([\s\S]*?)\n---", skill_text)
    if not fm:
        errors.append("SKILL.md missing YAML frontmatter")
    else:
        fm_body = fm.group(1)
        if "name: osint" not in fm_body:
            errors.append("SKILL.md frontmatter missing 'name: osint'")
        if "description:" not in fm_body:
            errors.append("SKILL.md frontmatter missing 'description:'")
        if "version:" not in fm_body:
            errors.append("SKILL.md frontmatter missing 'version:'")

    print(f"\nTOTAL SKILL LINES: {skill_lines} | LINKS CHECKED: {checked} | ERRORS: {len(errors)}")
    for err in errors:
        print(f"  ERROR: {err}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
