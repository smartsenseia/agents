#!/usr/bin/env bash
# Setup do ambiente: usado no devcontainer (postCreateCommand) e colado no campo
# "Setup script" do ambiente de nuvem das rotinas (claude.ai/code/routines).
set -e
python -m pip install --upgrade pip >/dev/null
python -m pip install "numpy>=1.26" "pyyaml>=6" "pytest>=8" "ruff>=0.6"
# PyTorch CPU para a nuvem (sem GPU). Na workstation, instale a versão CUDA.
# python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
echo "setup ok"
