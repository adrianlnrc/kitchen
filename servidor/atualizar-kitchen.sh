#!/usr/bin/env bash
# Fase 2: mantém /data/kitchen, /data/kitchen-dominios e /data/kitchen-loja (as cópias dentro do
# container) iguais ao GitHub. Rode no desktop, sem sudo (usuário no grupo docker), de dentro da pasta servidor/ do
# kitchen.
#
#   ./atualizar-kitchen.sh              atualiza agora
#   ./atualizar-kitchen.sh --instalar   liga um timer do systemd que atualiza a cada 5 min
#   ./atualizar-kitchen.sh --status     mostra o timer e as últimas execuções
#
# Só avança a cópia (pull --ff-only). Se a cópia tiver mudança local, alguém editou as regras fora
# de PR: o script não mistura nada, sai com erro e deixa um aviso para a melhoria semanal em
# Shared/melhoria/kitchen-pull.falhou.
set -euo pipefail
K=/data/kitchen
AVISO=/data/OpenBot/Shared/melhoria/kitchen-pull.falhou
no_container() { docker exec -u openbot openbot "$@"; }

case "${1:-}" in
  --instalar)
    d="$HOME/.config/systemd/user"; mkdir -p "$d"
    cat >"$d/kitchen-pull.service" <<EOF
[Unit]
Description=Atualiza /data/kitchen no container do OpenBot

[Service]
Type=oneshot
ExecStart=$(realpath "$0")
EOF
    cat >"$d/kitchen-pull.timer" <<'EOF'
[Unit]
Description=Atualiza /data/kitchen a cada 5 minutos

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min

[Install]
WantedBy=timers.target
EOF
    systemctl --user daemon-reload
    systemctl --user enable --now kitchen-pull.timer
    # Sem "linger", os timers do usuário param quando ninguém está logado no desktop.
    loginctl show-user "$USER" -p Linger | grep -q yes || echo "Falta: sudo loginctl enable-linger $USER"
    exit 0 ;;
  --status)
    systemctl --user list-timers kitchen-pull.timer --no-pager
    journalctl --user -u kitchen-pull.service -n 10 --no-pager
    exit 0 ;;
esac

falhou() {
  echo "FALHOU: $1" >&2
  no_container sh -c "printf '%s\t%s\n' \"\$(date -u +%FT%TZ)\" '$1' >> $AVISO"
  exit 1
}

atualiza() {  # atualiza <pasta>; imprime "mudou" quando a cópia avançou
  local r=$1 mudado antes depois
  no_container test -d "$r/.git" || return 0
  mudado=$(no_container git -C "$r" status --porcelain)
  [[ -z "$mudado" ]] || falhou "$r alterado fora de PR: $(echo "$mudado" | tr '\n' ' ')"
  antes=$(no_container git -C "$r" rev-parse HEAD)
  no_container git -C "$r" pull -q --ff-only || falhou "$r: git pull --ff-only recusou (commit local ou histórico reescrito)"
  depois=$(no_container git -C "$r" rev-parse HEAD)
  [[ "$antes" == "$depois" ]] && return 0
  echo "$r: ${antes:0:7} → ${depois:0:7}" >&2
  no_container git -C "$r" log --oneline "$antes..$depois" >&2
  echo mudou
}

k=$(atualiza "$K")
atualiza /data/kitchen-dominios >/dev/null
# Repositório privado de um time (regras da loja): mudou, refaz os links das skills de domínio.
l=$(atualiza /data/kitchen-loja)
if [[ -z "$k" ]]; then
  [[ -z "$l" ]] || no_container python3 "$K/servidor/ligar-instrucoes.py"
  exit 0
fi
# Skill nova ou apagada na cozinha, regra nova ou agente novo: refaz os links e os CLAUDE.md.
no_container env CLAUDE_SKILLS_DIR=/data/.claude/skills "$K/cli/instalar-cozinha" >/dev/null
no_container python3 "$K/servidor/ligar-instrucoes.py"
