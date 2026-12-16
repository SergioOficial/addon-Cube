#!/usr/bin/env python3
"""Comprueba que resourcepack/ contiene únicamente archivos de datos admitidos."""
from pathlib import Path
import argparse
import json
import sys

MAX_BYTES = 40 * 1024 * 1024
ALLOWED = {".json", ".vox", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".wav", ".ogg", ".obj", ".txt"}
IGNORED = {"README.md", ".DS_Store"}

def validate(root: Path) -> list[str]:
    errors = []
    manifest = root / "pack.json"
    if not manifest.is_file():
        return ["Falta pack.json de la plantilla oficial."]
    try:
        json.loads(manifest.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"pack.json no es JSON UTF-8 válido: {exc}"]

    files = [p for p in root.rglob("*") if p.is_file() and p.name not in IGNORED]
    if not files:
        return ["No hay contenido para empaquetar."]

    total = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        total += path.stat().st_size
        if path.suffix.lower() not in ALLOWED:
            errors.append(f"Extensión no permitida: {rel}")
        if path.suffix.lower() == ".zip":
            errors.append(f"No se permiten ZIP anidados: {rel}")
    if total > MAX_BYTES:
        errors.append(f"El contenido pesa {total / 1024 / 1024:.2f} MB; máximo 40 MB.")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("resourcepack"))
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    files = [p for p in args.root.rglob("*") if p.is_file() and p.name not in IGNORED]
    total = sum(p.stat().st_size for p in files)
    print(f"OK: {len(files)} archivos, {total / 1024:.1f} KB. JSON válido y extensiones permitidas.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
