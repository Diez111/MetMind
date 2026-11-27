#!/usr/bin/env python3
"""Valida los archivos JSON y YAML del repo.

- JSON: con la librería estándar, siempre.
- YAML: con PyYAML si está instalado. En CI se instala; localmente se avisa.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "target", "dist", "__pycache__"}


def files(suffixes: tuple[str, ...]):
    for path in sorted(ROOT.rglob("*")):
        if path.suffix.lower() not in suffixes or not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def main() -> int:
    errors: list[str] = []
    checked = 0

    for path in files((".json",)):
        checked += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: JSON inválido: {exc}")

    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None
        print("AVISO: PyYAML no instalado; los YAML no se validan.")

    if yaml is not None:
        for path in files((".yml", ".yaml")):
            checked += 1
            try:
                yaml.safe_load(path.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                errors.append(f"{path.relative_to(ROOT)}: YAML inválido: {exc}")

    for error in errors:
        print(error)
    print(f"\nArchivos de configuración revisados: {checked}")
    if errors:
        print(f"RESULTADO: {len(errors)} archivo(s) inválido(s).")
        return 1
    print("RESULTADO: JSON/YAML OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
