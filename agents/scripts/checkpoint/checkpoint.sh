#!/usr/bin/env bash
# Snapshot git de TUDO (inclusive não commitado) sem alterar working tree nem branch.
# Uso: checkpoint.sh "<motivo>"   ·   NO_PUSH=1 para não enviar a tag ao remoto
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
MOTIVO="${1:-manual}"
TS=$(date +%Y%m%d-%H%M%S)
TAG="checkpoint/$TS"
N=1; while git rev-parse -q --verify "refs/tags/$TAG" >/dev/null; do TAG="checkpoint/$TS-$N"; N=$((N+1)); done
if ! git rev-parse --verify -q HEAD >/dev/null; then
  echo "CHECKPOINT_FAIL repositório sem commits (faça o primeiro commit antes)"; exit 1
fi
git add -A
SNAP=$(git stash create "checkpoint $TS: $MOTIVO" || true)
git reset -q
TARGET="${SNAP:-HEAD}"
git tag -a "$TAG" "$TARGET" -m "$MOTIVO | branch $(git branch --show-current)"
REMOTE=no
if [ "${NO_PUSH:-0}" != "1" ] && git remote get-url origin >/dev/null 2>&1; then
  git push -q origin "$TAG" && REMOTE=yes
fi
mkdir -p .claude/yolo
echo "$(date -Iseconds) | $TAG | $(git rev-parse --short "$TARGET") | $MOTIVO | remote=$REMOTE" >> .claude/yolo/checkpoints.log
echo "CHECKPOINT_OK $TAG $(git rev-parse --short "$TARGET") remote=$REMOTE"
