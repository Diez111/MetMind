#!/usr/bin/env python3
"""Comprueba la estructura mínima de la plantilla y que los datos no estén versionados."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "NOTICE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "00-Inicio.md",
    ".gitignore",
    ".markdownlint-cli2.jsonc",
    ".github/workflows/ci.yml",
    ".metmind/system/AGENTS.md",
    ".metmind/system/CONVENCION.md",
    ".metmind/system/README.md",
    ".metmind/skills/explicar-simple/SKILL.md",
    ".metmind/skills/tutor-socratico/SKILL.md",
    ".metmind/skills/practica-grafito/SKILL.md",
    "scripts/scan-sensitive.sh",
    "scripts/install-system-files.sh",
    "scripts/check-links.py",
    "scripts/check-config.py",
    "scripts/check-all.sh",
    ".githooks/pre-commit",
]

REQUIRED_DIRS = [
    "Facultad/Materias",
    "Trabajo",
    "Vida/Diario",
    "Vida/Semanal",
    "Vida/Salud",
    "Economia",
]

REQUIRED_GITIGNORE = [
    "Vida/Diario",
    "Vida/Semanal",
    "Vida/Salud",
    "Economia",
    "Facultad/Materias",
    "Trabajo",
    ".obsidian/plugins/*/data.json",
    ".metamind/",
    ".obsidian-mcp/",
]


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"falta el archivo: {rel}")

    for rel in REQUIRED_DIRS:
        if not (ROOT / rel).is_dir():
            errors.append(f"falta la carpeta: {rel}")

    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in REQUIRED_GITIGNORE:
        if pattern not in gitignore:
            errors.append(f".gitignore no bloquea: {pattern}")

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8", errors="replace")
    if "GNU GENERAL PUBLIC LICENSE" not in license_text or "Version 3" not in license_text:
        errors.append("LICENSE no parece ser GPL-3.0")

    notice = (ROOT / "NOTICE").read_text(encoding="utf-8", errors="replace")
    if "GPL" not in notice and "General Public License" not in notice:
        errors.append("NOTICE no menciona la licencia")

    for script in ROOT.glob("scripts/*.sh"):
        if not (script.stat().st_mode & 0o111):
            errors.append(f"script sin permiso de ejecución: {script.relative_to(ROOT)}")

    # Los archivos de sistema no deben estar trackeados en la raíz.
    for name in ("AGENTS.md", "CONVENCION.md"):
        tracked = git("ls-files", "--error-unmatch", name)
        if tracked.returncode == 0:
            errors.append(f"{name} está trackeado en la raíz; debe vivir en .metmind/system/")

    # Los árboles de datos solo pueden trackear su .gitkeep o su README.
    allowed = {
        "Vida/Diario/.gitkeep",
        "Vida/Semanal/.gitkeep",
        "Vida/Salud/.gitkeep",
        "Facultad/Materias/.gitkeep",
        "Trabajo/README.md",
        "Trabajo/Trabajo.md",
        "Economia/README.md",
        "Economia/Economia.md",
    }
    tracked_data = git("ls-files", "Vida/Diario", "Vida/Semanal", "Vida/Salud", "Facultad/Materias", "Trabajo", "Economia")
    for line in tracked_data.stdout.splitlines():
        if line and line not in allowed:
            errors.append(f"dato versionado en árbol privado: {line}")

    for error in errors:
        print(error)
    print(f"\nArchivos clave: {len(REQUIRED_FILES)} · carpetas: {len(REQUIRED_DIRS)}")
    if errors:
        print(f"RESULTADO: {len(errors)} problema(s) de estructura.")
        return 1
    print("RESULTADO: estructura OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
