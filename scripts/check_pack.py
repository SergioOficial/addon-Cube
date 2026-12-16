#!/usr/bin/env python3
"""Comprueba que resourcepack/ contiene únicamente archivos de datos admitidos."""
from pathlib import Path
import json
import sys

ROOT = Path("resourcepack")
MAX_BYTES = 40 * 1024 * 1024
ALLOWED = {".json", ".vox", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".wav", ".ogg", ".obj", ".txt"}
IGNORED = {"README.md", ".DS_Store"}

def main() -> int:
    manifest = ROOT / "pack.json"
    if not manifest.is_file():
        print("ERROR: falta resourcepack/pack.json de la plantilla oficial.")
        return 2

    try:
        json.loads(manifest.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"ERROR: pack.json no es JSON UTF-8 válido: {exc}")
        return 2

    files = [p for p in ROOT.rglob("*") if p.is_file() and p.name not in IGNORED]
    if not files:
        print("ERROR: no hay contenido para empaquetar.")
        return 2

    errors = []
    total = 0
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        total += path.stat().st_size
        if path.suffix.lower() not in ALLOWED:
            errors.append(f"Extensión no permitida: {rel}")
        if path.suffix.lower() == ".zip":
            errors.append(f"No se permiten ZIP anidados: {rel}")

    if total > MAX_BYTES:
        errors.append(f"El contenido pesa {total / 1024 / 1024:.2f} MB; máximo 40 MB.")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    print(f"OK: {len(files)} archivos, {total / 1024:.1f} KB. JSON válido y extensiones permitidas.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
