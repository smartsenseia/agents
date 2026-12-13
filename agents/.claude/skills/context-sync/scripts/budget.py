#!/usr/bin/env python3
"""Verifica o orçamento do CLAUDE.md: ≤ 200 linhas, ≤ 40.000 caracteres,
≤ 8 decisões e ≤ 10 armadilhas no bloco AUTO. Sai com 1 se estourar."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

MAX_LINES, MAX_CHARS, MAX_DEC, MAX_LEARN = 200, 40_000, 8, 10


def main() -> int:
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    cm = Path(top or Path(__file__).resolve().parents[4]) / "CLAUDE.md"
    text = cm.read_text(encoding="utf-8")
    n_lines, n_chars = len(text.splitlines()), len(text)

    def bullets(header: str) -> int:
        m = re.search(rf"## {header}.*?\n(.*?)(?=\n## |\n<!-- CONTEXT:AUTO:END)", text, re.S)
        return len(re.findall(r"^- (?!\(nenhuma)", m.group(1), re.M)) if m else 0

    dec, learn = bullets("Decisões recentes"), bullets("Armadilhas aprendidas")
    problems = []
    if n_lines > MAX_LINES:
        problems.append(f"{n_lines} linhas (máx. {MAX_LINES})")
    if n_chars > MAX_CHARS:
        problems.append(f"{n_chars} caracteres (máx. {MAX_CHARS})")
    if dec > MAX_DEC:
        problems.append(f"{dec} decisões no bloco AUTO (máx. {MAX_DEC})")
    if learn > MAX_LEARN:
        problems.append(f"{learn} armadilhas no bloco AUTO (máx. {MAX_LEARN})")
    if problems:
        print("budget: ESTOUROU: " + "; ".join(problems) + ". Condense o bloco AUTO.", file=sys.stderr)
        return 1
    print(f"budget: ok ({n_lines} linhas, {n_chars} caracteres, {dec} decisões, {learn} armadilhas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
