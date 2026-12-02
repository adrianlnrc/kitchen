#!/usr/bin/env bash
# Fase 1: sobe o OpenBot no desktop. Rode no desktop, sem sudo (usuário no grupo docker),
# de dentro da pasta servidor/ do kitchen.
#
#   ./subir.sh            sobe ou atualiza o container
#   ./subir.sh --status   mostra estado, memória e disco
set -euo pipefail
cd "$(dirname "$0")"
VERSAO="${OPENBOT_VERSAO:-0.81.3}"   # versão fixada; o OpenBot não volta de versão depois de migrar o banco

if [[ "${1:-}" == "--status" ]]; then
  docker compose ps
  docker stats --no-stream openbot 2>/dev/null || true
  df -h /srv/cozinha | tail -1
  docker exec openbot openbot status 2>/dev/null || true
  exit 0
fi

ref=main; [[ "$VERSAO" != latest ]] && ref="v$VERSAO"
[[ -f seccomp.json ]] || curl -fsSLo seccomp.json "https://raw.githubusercontent.com/nightly-labs/openbot/$ref/docker/seccomp.json"
OPENBOT_VERSAO="$VERSAO" docker compose pull -q
OPENBOT_VERSAO="$VERSAO" docker compose up -d
docker compose ps

if ! docker exec openbot openbot status 2>/dev/null | grep -qi "signed in\|logged in\|conectad"; then
  echo
  echo "Falta entrar na conta do OpenBot (pede seu e-mail e o código que chega nele):"
  echo "  docker exec -it openbot openbot login"
fi
