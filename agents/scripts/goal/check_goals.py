#!/usr/bin/env python3
"""Verificação determinística das metas de project/08-goals.yaml.

Modos:
  --all                         roda o `check` de cada meta e grava docs/reports/goal/goal-status.{json,md}
  --tasks                       todas as specs approved/implemented têm todas as tarefas [X]
  --metric NOME --min X --source arquivo.json
  --scope-drift                 nenhum arquivo casa com out_of_scope_globs
  --seeds DIR --max-std X       desvio de val_iou_mean entre DIR/seeds/*.json ≤ X
Códigos: 0 = ok · 1 = não atende · 3 = bloqueado (artefato ausente, ex.: falta treino na GPU)
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

BLOCKED = 3


def root() -> Path:
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return Path(out.stdout.strip()) if out.returncode == 0 else Path(__file__).resolve().parents[2]


R = root()


def load_goals() -> dict:
    try:
        import yaml
    except ImportError:
        print("check_goals: instale pyyaml (pip install pyyaml)", file=sys.stderr)
        raise SystemExit(2) from None
    return yaml.safe_load((R / "project/08-goals.yaml").read_text(encoding="utf-8"))


def mode_tasks() -> int:
    bad = []
    for spec in sorted(R.glob("specs/*/spec.md")):
        st = re.search(r"^status:\s*(\w+)", spec.read_text(encoding="utf-8"), re.M)
        if not st or st.group(1) not in ("approved", "implemented"):
            continue
        tf = spec.parent / "tasks.md"
        if not tf.exists():
            bad.append(f"{spec.parent.name}: sem tasks.md")
            continue
        pend = re.findall(r"^- \[ \] (T\d{3})", tf.read_text(encoding="utf-8"), re.M)
        if pend:
            bad.append(f"{spec.parent.name}: pendentes {', '.join(pend)}")
    for b in bad:
        print(b)
    print("tasks: ok" if not bad else "tasks: pendências")
    return 0 if not bad else 1


def mode_metric(name: str, minimum: float, source: str) -> int:
    p = R / source
    if not p.exists():
        print(f"metric: {source} ausente (treino ainda não feito?)")
        return BLOCKED
    val = json.loads(p.read_text(encoding="utf-8")).get(name)
    if val is None:
        print(f"metric: chave {name} ausente em {source}")
        return 1
    print(f"metric: {name} = {val} (mín. {minimum})")
    return 0 if float(val) >= minimum else 1


def mode_scope_drift() -> int:
    globs_ = load_goals().get("out_of_scope_globs", []) or []
    hits = sorted({h for g in globs_ for h in glob.glob(str(R / g), recursive=True)})
    for h in hits:
        print(f"fora do escopo: {Path(h).relative_to(R)}")
    print("scope-drift: ok" if not hits else "scope-drift: DESVIO")
    return 0 if not hits else 1


def mode_seeds(directory: str, max_std: float) -> int:
    files = sorted((R / directory / "seeds").glob("*.json"))
    if len(files) < 3:
        print(f"seeds: {len(files)} arquivo(s) em {directory}/seeds (mín. 3)")
        return BLOCKED
    vals = [float(json.loads(f.read_text(encoding="utf-8"))["val_iou_mean"]) for f in files]
    sd = statistics.stdev(vals)
    print(f"seeds: n={len(vals)} média={statistics.mean(vals):.4f} desvio={sd:.4f} (máx. {max_std})")
    return 0 if sd <= max_std else 1


def mode_all() -> int:
    goals = load_goals()["goals"]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    rows, failing, blocked = [], [], []
    for g in goals:
        try:
            p = subprocess.run(g["check"], shell=True, cwd=R, capture_output=True, text=True, timeout=1800)
            code, out = p.returncode, (p.stdout + p.stderr).strip().splitlines()
        except subprocess.TimeoutExpired:
            code, out = 1, ["timeout"]
        if code == 0:
            status = "OK"
        elif code == BLOCKED:
            status = "BLOCKED"
            blocked.append(g["id"])
        else:
            status = "FALHA"
            failing.append(g["id"])
        rows.append({"id": g["id"], "statement": g["statement"], "status": status,
                     "evidence": (out[-1] if out else "")[:160]})
    total = len(goals)
    achieved = sum(r["status"] == "OK" for r in rows)
    if achieved == total:
        overall = "ACHIEVED"
    elif not failing and blocked:
        overall = "BLOCKED"
    else:
        overall = "NOT_ACHIEVED"
    result = {"date": dt.date.today().isoformat(), "commit": commit, "status": overall,
              "achieved": achieved, "total": total, "failing": failing + blocked, "goals": rows}
    out_dir = R / "docs/reports/goal"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "goal-status.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                                              encoding="utf-8")
    md = [f"# Status das metas: {result['date']} · commit {commit}", "",
          "| Meta | Status | Evidência |", "|---|---|---|"]
    md += [f"| {r['id']} {r['statement']} | {r['status']} | {r['evidence']} |" for r in rows]
    line = f"GOAL_STATUS: {overall} ({achieved}/{total})"
    if failing or blocked:
        line += f" | FALHAS: {', '.join(failing) or '-'} | BLOQUEADAS: {', '.join(blocked) or '-'}"
    line += f" | commit {commit}"
    md += ["", line]
    (out_dir / "goal-status.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0 if overall == "ACHIEVED" else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--tasks", action="store_true")
    ap.add_argument("--metric")
    ap.add_argument("--min", type=float)
    ap.add_argument("--source")
    ap.add_argument("--scope-drift", action="store_true")
    ap.add_argument("--seeds")
    ap.add_argument("--max-std", type=float, default=0.02)
    a = ap.parse_args()
    if a.all:
        return mode_all()
    if a.tasks:
        return mode_tasks()
    if a.metric:
        return mode_metric(a.metric, a.min if a.min is not None else 0.0, a.source or "")
    if a.scope_drift:
        return mode_scope_drift()
    if a.seeds:
        return mode_seeds(a.seeds, a.max_std)
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
