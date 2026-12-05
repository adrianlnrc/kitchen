#!/usr/bin/env bash
# Fase 2: liga uma pasta do Google Drive às pastas dos bots em /data/OpenBot/Shared. Roda no
# desktop (fora do container), sem sudo: o token do Google fica em ~/.config/rclone, que os bots não
# enxergam. Eles só veem os arquivos copiados.
#
#   ./drive.sh --instalar-rclone   baixa o rclone para ~/.local/bin (confere o SHA256)
#   ./drive.sh --configurar        liga a conta do Google (o Adrian cola o token; ver abaixo)
#   ./drive.sh                     copia agora
#   ./drive.sh --instalar          liga um timer do systemd que copia a cada 2 min
#   ./drive.sh --status            mostra o timer e as últimas execuções
#
# A raiz é uma pasta "Cozinha" do Drive do Adrian, compartilhada como Editor com uma conta Google
# só dos bots (a conta-robô): o token é dessa conta, então só alcança o que foi compartilhado com ela.
# Sempre copia, nunca apaga nem sobrescreve o que mudou do outro lado: arquivo apagado de um lado
# continua no outro. Docs, Sheets e Slides chegam como docx, xlsx e pptx.
set -euo pipefail
R=cozinha-drive
S=${DRIVE_SHARED:-/srv/cozinha/openbot-data/OpenBot/Shared}
B="$HOME/.local/bin"; export PATH="$B:$PATH"
AVISO="$S/melhoria/drive.falhou"

# Pastas ligadas: "baixa <Drive> <Shared>" traz para o servidor; "sobe <Shared> <Drive>" leva.
pastas() {
  baixa Estudio/brutos          estudio/brutos           # o bruto que o Adrian grava
  sobe  estudio/entregas        Estudio/entregas         # os criativos prontos (com o mesa.txt)
  baixa Estudio/aprovacoes      estudio/aprovacoes       # a resposta do Adrian na Mesa de criativos
  baixa Startup/para-o-time     startup/drive            # planilhas e documentos para o time ler
  sobe  startup/marketing/rascunhos Startup/rascunhos    # rascunhos do Marketing, para ler no celular
  sobe  mapa                    Mapa                     # o que cada agente carrega (mapa-agentes.py)
}

OPC=(--drive-export-formats docx,xlsx,pptx --log-level NOTICE)
FALHOU=()
baixa() { mkdir -p "$S/$2"; rclone copy "$R:$1" "$S/$2" "${OPC[@]}" || FALHOU+=("$1"); }
# --min-age: não sobe arquivo que ainda está sendo gravado (um render, por exemplo).
sobe() { [[ ! -d "$S/$1" ]] || rclone copy "$S/$1" "$R:$2" --min-age 2m "${OPC[@]}" || FALHOU+=("$1"); }
mkdirs() { rclone mkdir "$R:$1"; }

case "${1:-}" in
  --instalar-rclone)
    v=$(curl -fsSL https://downloads.rclone.org/version.txt | awk '{print $2}')
    t=$(mktemp -d); z="rclone-$v-linux-amd64.zip"
    curl -fsSLo "$t/$z" "https://downloads.rclone.org/$v/$z"
    curl -fsSL "https://downloads.rclone.org/$v/SHA256SUMS" | grep " $z\$" | (cd "$t" && sha256sum -c -)
    python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$t/$z" "$t"
    mkdir -p "$B"; install -m 755 "$t/rclone-$v-linux-amd64/rclone" "$B/rclone"; rm -rf "$t"
    rclone version | head -1
    exit 0 ;;
  --configurar)
    cat <<'EOF'
Antes, no Google (passo a passo em docs/estudo/perguntas-e-respostas.md, "Google Drive"):
  1. a conta-robô criada e a pasta "Cozinha" compartilhada com ela como Editor;
  2. no Google Cloud, um cliente OAuth "App para computador", com o app publicado (em "Teste" o
     token expira em 7 dias).
No Mac, rode  rclone authorize drive <client_id> <client_secret>  e entre com a CONTA-ROBÔ.
EOF
    read -rp "ID da pasta Cozinha (o fim do link dela no Drive): " pasta
    read -rp "client_id: " cid
    read -rsp "client_secret: " csec; echo
    read -rsp "token (o JSON que o rclone authorize imprimiu): " tok; echo
    rclone config create "$R" drive scope=drive root_folder_id="$pasta" \
      client_id="$cid" client_secret="$csec" token="$tok" --non-interactive >/dev/null
    chmod 600 "$HOME/.config/rclone/rclone.conf"
    for p in Estudio/brutos Estudio/entregas Startup/para-o-time Startup/rascunhos; do mkdirs "$p"; done
    rclone lsd "$R:" --max-depth 2
    exit 0 ;;
  --instalar)
    d="$HOME/.config/systemd/user"; mkdir -p "$d"
    cat >"$d/drive-sync.service" <<EOF
[Unit]
Description=Copia entre o Google Drive e /data/OpenBot/Shared

[Service]
Type=oneshot
ExecStart=$(realpath "$0")
EOF
    cat >"$d/drive-sync.timer" <<'EOF'
[Unit]
Description=Copia o Google Drive a cada 2 minutos

[Timer]
OnBootSec=3min
OnUnitActiveSec=2min

[Install]
WantedBy=timers.target
EOF
    systemctl --user daemon-reload
    systemctl --user enable --now drive-sync.timer
    loginctl show-user "$USER" -p Linger | grep -q yes || echo "Falta: sudo loginctl enable-linger $USER"
    exit 0 ;;
  --status)
    systemctl --user list-timers drive-sync.timer --no-pager
    journalctl --user -u drive-sync.service -n 15 --no-pager
    exit 0 ;;
esac

# Uma cópia de cada vez: um vídeo grande pode levar mais que os 2 min do timer.
mkdir -p "$HOME/.cache"; exec 9>"$HOME/.cache/drive-sync.lock"
flock -n 9 || exit 0
docker exec -u openbot openbot python3 /data/kitchen/servidor/mapa-agentes.py || FALHOU+=(mapa)
docker exec -u openbot openbot python3 /data/kitchen/servidor/mesa-criativos.py || FALHOU+=(mesa)
pastas
if (( ${#FALHOU[@]} )); then
  mkdir -p "$(dirname "$AVISO")"
  printf '%s\tcópia com o Drive falhou em: %s (./drive.sh --status)\n' "$(date -u +%FT%TZ)" "${FALHOU[*]}" >>"$AVISO"
  exit 1
fi
