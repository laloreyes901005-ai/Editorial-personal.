#!/usr/bin/env python3
"""Auditoría heurística básica de TXT/Markdown; no sustituye edición profesional."""
from pathlib import Path
import re, sys

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python auditar_manuscrito.py manuscrito.md")
    p = Path(sys.argv[1])
    if not p.is_file():
        raise SystemExit(f"No se encuentra: {p}")
    s = p.read_text(encoding="utf-8")
    words = re.findall(r"\b[\wÁÉÍÓÚÜÑáéíóúüñ'-]+\b", s)
    paras = [x for x in re.split(r"\n\s*\n", s) if x.strip()]
    headings = re.findall(r"(?m)^\s{0,3}#{1,6}\s+.+$", s)
    print(f"Archivo: {p.name}\nPalabras aprox.: {len(words)}\nPárrafos: {len(paras)}\nEncabezados: {len(headings)}")
    patterns = {
        "espacios dobles": r" {2,}",
        "espacio antes de puntuación": r"\s+[,.!?;:]",
        "puntuación repetida": r"[,.!?;:]{2,}",
        "marcadores pendientes": r"\[(?:POR CONFIRMAR|FUENTE PENDIENTE|REVISAR)[^\]]*\]",
        "TODO/FIXME": r"\b(?:TODO|FIXME)\b",
    }
    print("\nSeñales:")
    for name, pat in patterns.items():
        found = list(re.finditer(pat, s, re.I))
        print(f"- {name}: {len(found)}")
        for m in found[:4]:
            print(f"  línea {s.count(chr(10), 0, m.start()) + 1}: {m.group()!r}")
    print("\nNo evalúa calidad literaria, exactitud factual, plagio ni corrección completa.")

if __name__ == "__main__":
    main()
