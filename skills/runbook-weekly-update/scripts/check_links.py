#!/usr/bin/env python3
"""Check Markdown links in the runbook.

Reports:
  BROKEN  relative links whose target file doesn't exist
  MAIN    GitHub links to /tree/main or /blob/main: fine only if the work
          really is on main (see code/README.md), and a tag is safer

Usage (from repo root): python skills/runbook-weekly-update/scripts/check_links.py [root]
Exit code 1 if any broken links were found.
"""
import re
import sys
from pathlib import Path

INLINE_CODE = re.compile(r"`[^`]*`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
MAIN = re.compile(r"github\.com/[^/]+/[^/]+/(tree|blob)/(main|master)\b")
SKIP_DIRS = {".git", "site", ".venv", "node_modules"}


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    broken, on_main = [], []
    for md in sorted(root.rglob("*.md")):
        rel_md = md.relative_to(root)
        if SKIP_DIRS & set(rel_md.parts):
            continue
        in_code = False
        for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_code = not in_code
            if in_code:
                continue
            for target in LINK.findall(INLINE_CODE.sub("", line)):
                if target.startswith(("http://", "https://")):
                    if MAIN.search(target) and "/ai-consulting-runbook/" not in target:
                        on_main.append(f"{rel_md}:{n}  {target}")
                    continue
                if target.startswith(("#", "mailto:")) or "<" in target:
                    continue
                path = target.split("#", 1)[0]
                if path and not (md.parent / path).exists():
                    broken.append(f"{rel_md}:{n}  {target}")
    for item in broken:
        print(f"BROKEN  {item}")
    for item in on_main:
        print(f"MAIN    {item}")
    print(f"\n{len(broken)} broken, {len(on_main)} main-branch links")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
