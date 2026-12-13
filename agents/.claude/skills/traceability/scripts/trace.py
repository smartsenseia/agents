#!/usr/bin/env python3
"""Matriz de rastreabilidade REQ -> spec -> tarefas -> testes. Gera project/07-traceability.md."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path


def root() -> Path:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        if out.returncode == 0:
            return Path(out.stdout.strip())
    except FileNotFoundError:
        pass
    return Path(__file__).resolve().parents[4]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fail-on-gap", action="store_true")
    args = ap.parse_args()
    r = root()

    req_file = r / "project/02-requirements.md"
    reqs = sorted(set(re.findall(r"\bREQ-\d{3}\b", req_file.read_text(encoding="utf-8")))) if req_file.exists() else []

    specs: dict[str, list[str]] = {q: [] for q in reqs}
    tasks: dict[str, str] = {}
    for spec in sorted(r.glob("specs/*/spec.md")):
        text = spec.read_text(encoding="utf-8")
        found = set(re.findall(r"\bREQ-\d{3}\b", text))
        tfile = spec.parent / "tasks.md"
        if tfile.exists():
            t = tfile.read_text(encoding="utf-8")
            done = len(re.findall(r"^- \[[xX]\]", t, re.M))
            total = len(re.findall(r"^- \[[ xX]\]", t, re.M))
            tasks[spec.parent.name] = f"{done}/{total}"
        for q in found:
            specs.setdefault(q, []).append(spec.parent.name)

    tests: dict[str, list[str]] = {q: [] for q in specs}
    for tf in sorted(r.glob("tests/**/*.py")):
        text = tf.read_text(encoding="utf-8")
        for q in set(re.findall(r"\bREQ-\d{3}\b", text)):
            tests.setdefault(q, []).append(str(tf.relative_to(r)))

    lines = ["# Rastreabilidade (gerado por trace.py; não editar)", "",
             "| Requisito | Specs | Tarefas | Testes | Status |", "|---|---|---|---|---|"]
    gaps = []
    for q in sorted(specs):
        sp = specs.get(q, [])
        ts = tests.get(q, [])
        tk = ", ".join(f"{s} ({tasks.get(s, '-')})" for s in sp) or "-"
        ok = bool(sp) and bool(ts)
        if not ok:
            gaps.append(q)
        lines.append(f"| {q} | {', '.join(sp) or '-'} | {tk} | {', '.join(ts) or '-'} | {'OK' if ok else 'LACUNA'} |")
    lines += ["", f"Lacunas: {', '.join(gaps) if gaps else 'nenhuma'}"]
    (r / "project/07-traceability.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 1 if (args.fail_on_gap and gaps) else 0


if __name__ == "__main__":
    raise SystemExit(main())
