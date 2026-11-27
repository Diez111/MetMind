#!/usr/bin/env python3
"""Verifica que los links internos del vault apunten a archivos que existen.

- Wikilinks: [[Ruta/Nota]], [[Ruta/Nota|alias]], [[Ruta/Nota#seccion]]
- Links Markdown: [texto](ruta), ![alt](ruta)
- Ignora URLs externas, anclas y ejemplos con placeholders.
- No sigue links: solo comprueba que el archivo destino exista.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "target", "dist", "__pycache__"}
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
MDLINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
EXTERNAL = ("http://", "https://", "mailto:", "tel:", "data:", "ftp://")
PLACEHOLDERS = ("<", ">", "{", "}", "*", "...", "…", "TODO", "AAAA", "gggg")


def strip_code(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else INLINE_CODE.sub("", line))
    return "\n".join(out)


def clean_target(raw: str) -> str:
    target = unquote(raw.strip())
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1].strip()
    target = target.split("#", 1)[0].split("?", 1)[0].strip()
    return target


def is_ignored(target: str) -> bool:
    if not target:
        return True
    lowered = target.lower()
    if lowered.startswith(EXTERNAL):
        return True
    return any(mark in target for mark in PLACEHOLDERS)


def candidates(base: Path, target: str):
    if target.startswith("/"):
        target = target[1:]
    roots = [base, ROOT, ROOT / ".metmind" / "system"]
    for root in roots:
        path = root / target
        yield path
        if path.suffix == "":
            yield Path(str(path) + ".md")
            yield path / "README.md"
            yield path / "index.md"
        if path.is_dir():
            yield path / "README.md"
            yield path / "index.md"


def exists(base: Path, target: str) -> bool:
    return any(path.is_file() for path in candidates(base, target))


def main() -> int:
    problems: list[str] = []
    checked = 0
    for md in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP_DIRS for part in md.parts):
            continue
        checked += 1
        text = strip_code(md.read_text(encoding="utf-8", errors="replace"))
        rel = md.relative_to(ROOT)

        for match in WIKILINK.finditer(text):
            raw = match.group(1)
            target = clean_target(raw.split("|", 1)[0])
            if is_ignored(target):
                continue
            if not exists(ROOT, target):
                problems.append(f"{rel}: wikilink roto -> [[{raw}]]")

        for match in MDLINK.finditer(text):
            raw = match.group(1)
            target = clean_target(raw)
            if is_ignored(target):
                continue
            if not exists(md.parent, target):
                problems.append(f"{rel}: link roto -> {raw}")

    for problem in problems:
        print(problem)
    print(f"\nArchivos Markdown revisados: {checked}")
    if problems:
        print(f"RESULTADO: {len(problems)} link(s) roto(s).")
        return 1
    print("RESULTADO: links internos OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
