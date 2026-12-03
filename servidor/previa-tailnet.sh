#!/usr/bin/env bash
# Leva as vagas de prévia (cli/previa, portas 8800-8809 no localhost do desktop) aos aparelhos da
# tailnet, em HTTPS: https://<desktop>.<tailnet>.ts.net:8800 abre no Mac e no iPhone com o
# Tailscale ligado. Nada fica público. Rode no desktop, de dentro da pasta servidor/ do kitchen.
#
#   ./previa-tailnet.sh            liga as 10 vagas e grava PREVIA_HOST para os agentes
#   ./previa-tailnet.sh --status   mostra o que o tailscale serve publica
#   ./previa-tailnet.sh --desligar tira as vagas da tailnet
#
# Pede sudo para o `tailscale serve`, a menos que o usuário seja operador do Tailscale
# (sudo tailscale set --operator=$USER).
set -euo pipefail
ts() { tailscale "$@" 2>/dev/null || sudo tailscale "$@"; }

case "${1:-}" in
  --status) ts serve status; exit 0 ;;
  --desligar) for p in $(seq 8800 8809); do ts serve --https="$p" off 2>/dev/null || true; done; exit 0 ;;
esac

for p in $(seq 8800 8809); do
  ts serve --bg --https="$p" "http://127.0.0.1:$p" >/dev/null
done
host=$(tailscale status --json | python3 -c "import json,sys; print(json.load(sys.stdin)['Self']['DNSName'].rstrip('.'))")
# Os agentes leem PREVIA_HOST pelo settings.json global (o OpenBot repassa o "env" dele).
docker exec -i -u openbot openbot python3 - "$host" <<'PY'
import json, os, sys
p = "/data/.claude/settings.json"
s = json.load(open(p)) if os.path.exists(p) else {}
s.setdefault("env", {})["PREVIA_HOST"] = sys.argv[1]
json.dump(s, open(p, "w"), indent=2, ensure_ascii=False)
PY
echo "vagas na tailnet: https://$host:8800 … :8809"
