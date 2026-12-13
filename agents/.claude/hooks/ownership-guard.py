#!/usr/bin/env python3
"""PreToolUse (Edit|Write): posse de arquivos entre teammates/subagentes.
Usa .claude/skills/team-feature/ownership.yaml. Só atua quando o hook recebe a
identidade do agente (campo agent_type/agent_name no JSON de entrada, conforme a
versão do Claude Code). Sem identidade, ou papel não listado, permite."""
import fnmatch
import json
import os
import sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
ti = data.get("tool_input", {}) or {}
f = ti.get("file_path") or ti.get("path") or ""
agent = data.get("agent_type") or data.get("agent_name") or ""
if not f or not agent:
    sys.exit(0)
root = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
rel = os.path.relpath(f, root)
try:
    import yaml
    own = yaml.safe_load(open(os.path.join(root, ".claude/skills/team-feature/ownership.yaml"), encoding="utf-8"))
except Exception:
    sys.exit(0)
roles = own.get("roles", {}) or {}
if agent not in roles:
    sys.exit(0)
allowed = list(roles[agent].get("paths", [])) + list(own.get("shared", []) or [])
if any(fnmatch.fnmatch(rel, p) for p in allowed):
    sys.exit(0)
print(f"ownership-guard: '{agent}' não é dono de {rel}. Peça ao dono por mensagem ou crie uma tarefa.",
      file=sys.stderr)
sys.exit(2)
