#!/usr/bin/env python3
"""Readiness check for an Ironhack lab before submission.

Usage: python check_lab.py [lab_repo_root]

Reports:
  PLACEHOLDER  template text left in lab_proof.md (<...>, TODO, "not run yet")
  MISSING      relative links or files named in lab_proof.md that don't exist
  NO-OUTPUT    notebooks with code cells but no saved outputs
  SECRET?      strings that look like API keys, or a committed .env file
Exit code 1 if anything was found.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PLACEHOLDERS = [
    (re.compile(r"<[a-z][^<>\n]{3,}>", re.I), "template placeholder"),
    (re.compile(r"\bTODO\b"), "TODO"),
    (re.compile(r"not run yet", re.I), "test not run"),
    (re.compile(r"⬜|not graded", re.I), "ungraded marker"),
    (re.compile(r"\[Your Name\]", re.I), "author placeholder"),
]
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
INLINE_CODE = re.compile(r"`[^`]*`")
SECRET = re.compile(r"(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,})")
HTML_TAGS = {"br", "details", "summary", "img", "sub", "sup", "b", "i"}


def tracked_files(root: Path) -> list[Path]:
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files"], capture_output=True, text=True, check=True
        ).stdout.split()
        return [root / f for f in out]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]


def check_proof(root: Path, findings: list[str]) -> None:
    proof = root / "lab_proof.md"
    if not proof.exists():
        findings.append("MISSING      lab_proof.md")
        return
    in_code = False
    for n, line in enumerate(proof.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        text = INLINE_CODE.sub("", line)
        for pattern, label in PLACEHOLDERS:
            for m in pattern.finditer(text):
                tag = m.group(0).strip("<>").split()[0].lower()
                if label == "template placeholder" and tag in HTML_TAGS:
                    continue
                findings.append(f"PLACEHOLDER  lab_proof.md:{n}  {label}: {line.strip()[:90]}")
                break
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if path and not (proof.parent / path).exists():
                findings.append(f"MISSING      lab_proof.md:{n}  {target}")


def check_notebooks(files: list[Path], root: Path, findings: list[str]) -> None:
    for nb in (f for f in files if f.suffix == ".ipynb"):
        try:
            cells = json.loads(nb.read_text(encoding="utf-8")).get("cells", [])
        except (json.JSONDecodeError, UnicodeDecodeError):
            findings.append(f"NO-OUTPUT    {nb.relative_to(root)}  (not valid notebook JSON)")
            continue
        code = [c for c in cells if c.get("cell_type") == "code" and "".join(c.get("source", [])).strip()]
        if not code:
            findings.append(f"NO-OUTPUT    {nb.relative_to(root)}  (no code yet)")
        elif not any(c.get("outputs") for c in code):
            findings.append(f"NO-OUTPUT    {nb.relative_to(root)}  ({len(code)} code cells, none run)")


def check_secrets(files: list[Path], root: Path, findings: list[str]) -> None:
    for f in files:
        rel = f.relative_to(root)
        if f.name == ".env":
            findings.append(f"SECRET?      {rel}  (.env is committed)")
            continue
        if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"} or not f.exists():
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for m in SECRET.finditer(text):
            findings.append(f"SECRET?      {rel}  looks like a key: {m.group(0)[:8]}…")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    files = tracked_files(root)
    findings: list[str] = []
    check_proof(root, findings)
    check_notebooks(files, root, findings)
    check_secrets(files, root, findings)
    for line in findings:
        print(line)
    print(f"\n{len(findings)} item(s) to fix" if findings else "Ready: no issues found")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
