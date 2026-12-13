#!/usr/bin/env bash
# Restaura o conteúdo dos arquivos versionados para um checkpoint.
# Uso: rollback.sh <tag> [--yes]   (sem tag: lista os checkpoints)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
TAG="${1:-}"
if [ -z "$TAG" ]; then
  git tag -l 'checkpoint/*' --sort=-creatordate | head -20
  exit 0
fi
git rev-parse -q --verify "$TAG^{commit}" >/dev/null || { echo "Tag $TAG não encontrada"; exit 1; }
echo "Alterações em relação a $TAG:"
git diff --stat "$TAG" || true
if [ "${2:-}" != "--yes" ]; then
  read -r -p "Restaurar o working tree para $TAG? Digite sim: " R
  [ "$R" = "sim" ] || { echo "Cancelado."; exit 1; }
fi
scripts/checkpoint/checkpoint.sh "pre-rollback para $TAG"
git checkout "$TAG" -- . ':!.claude/yolo/checkpoints.log'
echo "Restaurado para $TAG."
echo "Arquivos criados depois do checkpoint (não removidos automaticamente):"
git ls-files --others --exclude-standard | head -20
echo off > .claude/yolo/STATE
