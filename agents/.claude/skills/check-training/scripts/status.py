#!/usr/bin/env python3
"""Resumo de até 10 linhas do estado de um treino: progresso, NaN/OOM, log parado, GPU."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import time
from pathlib import Path


def latest_run(base: Path) -> Path | None:
    runs = [p for p in base.glob("*") if p.is_dir() and p.name != "best"]
    return max(runs, key=lambda p: p.stat().st_mtime) if runs else None


def main() -> int:
    base = Path("experiments")
    run = Path(sys.argv[1]) if len(sys.argv) > 1 else latest_run(base)
    if run is None or not run.exists():
        print("Nenhuma run encontrada em experiments/.")
        return 1
    log = run / "train.log"
    print(f"Run: {run.name}")
    if (run / "metrics.json").exists():
        print("Status: TERMINADA (metrics.json presente)")
    if not log.exists():
        print("Sem train.log ainda.")
    else:
        lines = log.read_text(errors="ignore").splitlines()[-200:]
        text = "\n".join(lines)
        epochs = re.findall(r"epoch\s*[:=]?\s*(\d+)", text, re.I)
        losses = re.findall(r"loss\s*[:=]\s*([0-9.eE+-]+|nan)", text, re.I)
        ious = re.findall(r"val_iou\w*\s*[:=]\s*([0-9.]+)", text, re.I)
        print(f"Época: {epochs[-1] if epochs else '?'} · loss: {losses[-1] if losses else '?'}"
              f" · val IoU: {ious[-1] if ious else '?'}")
        if re.search(r"\bnan\b", text, re.I):
            print("ALERTA: NaN detectado no log")
        if re.search(r"out of memory|CUDA error", text, re.I):
            print("ALERTA: erro de memória/CUDA no log")
        idle = (time.time() - log.stat().st_mtime) / 60
        if idle > 15 and not (run / "metrics.json").exists():
            print(f"ALERTA: log sem atualização há {idle:.0f} min (travado?)")
    if shutil.which("nvidia-smi"):
        q = subprocess.run(["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total",
                            "--format=csv,noheader"], capture_output=True, text=True)
        print(f"GPU: {q.stdout.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
