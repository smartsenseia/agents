#!/usr/bin/env python3
"""Reescreve o trecho STATE do bloco AUTO do CLAUDE.md a partir de fontes determinísticas.
Não usa modelo (zero tokens). Também grava .claude/context/state.json."""
from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import subprocess
from pathlib import Path


def sh(*cmd: str, timeout: int = 5) -> str:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return out.stdout.strip() if out.returncode == 0 else ""
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return ""


ROOT = Path(sh("git", "rev-parse", "--show-toplevel") or Path(__file__).resolve().parents[4])


def spec_status(spec_md: Path) -> str:
    m = re.search(r"^status:\s*(\w+)", spec_md.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "?"


def task_counts(tasks_md: Path) -> tuple[int, int]:
    if not tasks_md.exists():
        return 0, 0
    t = tasks_md.read_text(encoding="utf-8")
    return len(re.findall(r"^- \[[xX]\]", t, re.M)), len(re.findall(r"^- \[[ xX]\]", t, re.M))


def active_spec() -> Path | None:
    branch = sh("git", "branch", "--show-current")
    m = re.search(r"(\d{3})", branch)
    if m:
        hits = sorted(ROOT.glob(f"specs/{m.group(1)}-*/spec.md"))
        if hits:
            return hits[0].parent
    for spec in sorted(ROOT.glob("specs/*/spec.md")):
        done, total = task_counts(spec.parent / "tasks.md")
        if spec_status(spec) == "approved" and done < total:
            return spec.parent
    return None


def main() -> int:
    state: dict = {"last_sync_at": dt.datetime.now().isoformat(timespec="minutes"),
                   "last_sync_commit": sh("git", "rev-parse", "HEAD"),
                   "branch": sh("git", "branch", "--show-current")}
    lines = []

    sp = active_spec()
    if sp:
        done, total = task_counts(sp / "tasks.md")
        st = spec_status(sp / "spec.md")
        state["active_spec"] = {"name": sp.name, "status": st, "done": done, "total": total}
        lines.append(f"- Spec ativa: {sp.name} ({st}), {done}/{total} tarefas [X]")
    else:
        lines.append("- Spec ativa: nenhuma")

    gs = ROOT / "docs/reports/goal/goal-status.json"
    if gs.exists():
        g = json.loads(gs.read_text(encoding="utf-8"))
        failing = ", ".join(g.get("failing", [])) or "nenhuma"
        lines.append(f"- Metas: {g.get('achieved', '?')}/{g.get('total', '?')} "
                     f"(status {g.get('status', '?')}; faltam: {failing}), auditoria {g.get('date', '?')}")
        state["goals"] = g
    else:
        lines.append("- Metas: sem auditoria ainda (rode /goal-check)")

    best = ROOT / "experiments/best/metrics.json"
    if best.exists():
        m = json.loads(best.read_text(encoding="utf-8"))
        run = (ROOT / "experiments/best").resolve().name
        lines.append(f"- Melhor run: {run}, val IoU {m.get('val_iou_mean', '?')}")
        state["best_run"] = {"run": run, "val_iou_mean": m.get("val_iou_mean")}

    if shutil.which("gh"):
        prs = sh("gh", "pr", "list", "--search", "head:claude/", "--json", "number,headRefName,isDraft",
                 "--limit", "5", timeout=8)
        if prs:
            items = json.loads(prs)
            if items:
                txt = ", ".join(f"#{p['number']} {p['headRefName']}{' (draft)' if p['isDraft'] else ''}"
                                for p in items)
                lines.append(f"- PRs de rotinas: {txt}")
                state["routine_prs"] = items

    yolo = (ROOT / ".claude/yolo/STATE")
    ystate = yolo.read_text().strip() if yolo.exists() else "off"
    last_cp = ""
    log = ROOT / ".claude/yolo/checkpoints.log"
    if log.exists():
        rows = [r for r in log.read_text(encoding="utf-8").splitlines() if r and not r.startswith("#")
                and "checkpoint/" in r]
        if rows:
            last_cp = rows[-1].split("|")[1].strip()
    lines.append(f"- YOLO: {ystate}" + (f" · último checkpoint: {last_cp}" if last_cp else ""))
    state["yolo"] = ystate

    cm = ROOT / "CLAUDE.md"
    text = cm.read_text(encoding="utf-8")
    new_block = "<!-- STATE:START -->\n" + "\n".join(lines) + "\n<!-- STATE:END -->"
    text2, n = re.subn(r"<!-- STATE:START -->.*?<!-- STATE:END -->", new_block, text, flags=re.S)
    if n == 0:
        print("render_state: marcadores STATE não encontrados no CLAUDE.md; nada alterado.")
        return 1
    if text2 != text:
        cm.write_text(text2, encoding="utf-8")
    (ROOT / ".claude/context").mkdir(parents=True, exist_ok=True)
    (ROOT / ".claude/context/state.json").write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n",
                                                      encoding="utf-8")
    print("render_state: ok\n" + "\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
