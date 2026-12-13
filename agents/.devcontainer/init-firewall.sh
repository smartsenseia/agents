#!/usr/bin/env bash
# Firewall de saída por allowlist. Simplificado: IPs de CDN mudam, então se algo
# legítimo for bloqueado, adicione o domínio em ALLOWED e reinicie o container,
# ou defina FIREWALL_DISABLED=1 em devcontainer.json (containerEnv).
set -euo pipefail

if [ "${FIREWALL_DISABLED:-0}" = "1" ]; then
  echo "Firewall desativado (FIREWALL_DISABLED=1)."
  exit 0
fi

ALLOWED=(
  api.anthropic.com claude.ai statsig.anthropic.com sentry.io
  github.com api.github.com codeload.github.com objects.githubusercontent.com
  raw.githubusercontent.com uploads.github.com api.githubcopilot.com
  pypi.org files.pythonhosted.org registry.npmjs.org astral.sh
  marketplace.visualstudio.com update.code.visualstudio.com
)

iptables -F OUTPUT
iptables -A OUTPUT -o lo -j ACCEPT
iptables -A OUTPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
iptables -A OUTPUT -p udp --dport 53 -j ACCEPT
iptables -A OUTPUT -p tcp --dport 53 -j ACCEPT
# rede do host (VS Code server / docker bridge)
HOST_NET=$(ip route | awk '/default/ {print $3}' | head -1)
[ -n "$HOST_NET" ] && iptables -A OUTPUT -d "${HOST_NET%.*}.0/24" -j ACCEPT

for d in "${ALLOWED[@]}"; do
  for ip in $(dig +short A "$d" | grep -E '^[0-9.]+$' || true); do
    iptables -A OUTPUT -d "$ip" -j ACCEPT
  done
done

# Faixas oficiais do GitHub
curl -fsS https://api.github.com/meta | jq -r '.git[], .web[], .api[]' | grep -v ':' | sort -u |
  while read -r cidr; do iptables -A OUTPUT -d "$cidr" -j ACCEPT; done || true

iptables -A OUTPUT -j REJECT
echo "Firewall ativo: saída restrita a ${#ALLOWED[@]} domínios + GitHub."
