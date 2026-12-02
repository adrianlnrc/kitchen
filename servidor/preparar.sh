#!/usr/bin/env bash
# Fase 0 da cozinha no desktop Ubuntu Server 24.04. Rode NO DESKTOP, como root (sudo).
#
#   sudo ./preparar.sh --usuario <seu_usuario> [--disco /dev/sdX [--formatar]] [--simular]
#
# O que faz (pode rodar de novo: cada passo pula o que já está pronto):
#   1. Disco de dados: monta o HD em /srv/cozinha (por UUID, no fstab).
#      --formatar APAGA o disco e cria ext4; pede para digitar o nome do disco antes. Se o disco
#      já tem sistema de arquivos, também exige --apagar-dados-existentes.
#      Sem --disco, usa /srv/cozinha no SSD.
#   2. Docker Engine pelo repositório oficial; com --disco, os dados dele vão para o disco.
#   3. Tailscale (instala e conecta se faltar; o acesso do Mac é SSH comum pela tailnet).
#   4. Põe <seu_usuario> no grupo docker.
#   5. Cria /srv/cozinha/openbot-data (dono UID 1000, o usuário da imagem do OpenBot).
#
# --simular só mostra os comandos, sem executar nada.
set -euo pipefail

USUARIO="" DISCO="" FORMATAR=0 SIMULAR=0 TEM_DADOS=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --usuario) USUARIO="$2"; shift 2 ;;
    --disco) DISCO="$2"; shift 2 ;;
    --formatar) FORMATAR=1; shift ;;
    --simular) SIMULAR=1; shift ;;
    --apagar-dados-existentes) TEM_DADOS=1; shift ;;
    *) echo "opção desconhecida: $1"; exit 2 ;;
  esac
done
[[ -n "$USUARIO" ]] || { echo "falta --usuario <seu_usuario>"; exit 2; }
[[ $SIMULAR -eq 1 || $EUID -eq 0 ]] || { echo "rode com sudo"; exit 2; }
id "$USUARIO" >/dev/null 2>&1 || [[ $SIMULAR -eq 1 ]] || { echo "usuário $USUARIO não existe"; exit 2; }
BASE=/srv/cozinha

passo() { echo; echo "── $*"; }
rodar() { echo "+ $*"; [[ $SIMULAR -eq 1 ]] || bash -c "$*"; }

passo "1. Disco de dados em $BASE"
if mountpoint -q "$BASE" 2>/dev/null; then
  echo "já montado: $(findmnt -no SOURCE "$BASE")"
elif [[ -n "$DISCO" ]]; then
  [[ -b "$DISCO" || $SIMULAR -eq 1 ]] || { echo "$DISCO não é um disco"; exit 2; }
  if [[ $FORMATAR -eq 1 ]]; then
    lsblk -o NAME,SIZE,MODEL,FSTYPE,MOUNTPOINTS "$DISCO" 2>/dev/null || true
    # Regra nascida de um HD "não usado" que tinha 802 GB de dados: disco com sistema de arquivos
    # só é formatado com --apagar-dados-existentes, depois de alguém olhar o que há nele.
    if [[ -n "$(lsblk -nro FSTYPE "$DISCO" 2>/dev/null | tr -d '[:space:]')" && $TEM_DADOS -eq 0 ]]; then
      echo "$DISCO já tem sistema de arquivos (talvez dados). Monte só leitura, confira, e só então"
      echo "rode com --apagar-dados-existentes."
      exit 2
    fi
    if [[ $SIMULAR -eq 0 ]]; then
      if findmnt -rno SOURCE | grep -q "^$DISCO"; then echo "$DISCO tem partição montada; não formato"; exit 2; fi
      read -r -p "TUDO em $DISCO será apagado. Digite o nome do disco ($DISCO) para confirmar: " ok
      [[ "$ok" == "$DISCO" ]] || { echo "cancelado"; exit 1; }
    fi
    rodar "wipefs -a $DISCO && mkfs.ext4 -F -L cozinha $DISCO"
  fi
  UUID="$( [[ $SIMULAR -eq 1 ]] && echo '<uuid>' || blkid -s UUID -o value "$DISCO" )"
  [[ -n "$UUID" ]] || { echo "$DISCO não tem sistema de arquivos; use --formatar"; exit 2; }
  rodar "mkdir -p $BASE"
  grep -q "$UUID" /etc/fstab 2>/dev/null || rodar "echo 'UUID=$UUID $BASE ext4 defaults,noatime 0 2' >> /etc/fstab"
  rodar "systemctl daemon-reload && mount $BASE"
else
  echo "sem --disco: $BASE fica no SSD"
  rodar "mkdir -p $BASE"
fi

passo "2. Docker Engine"
if command -v docker >/dev/null; then
  echo "já instalado: $(docker --version)"
else
  rodar "install -m 0755 -d /etc/apt/keyrings"
  rodar "curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc"
  rodar "echo \"deb [arch=\$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \$(. /etc/os-release && echo \$VERSION_CODENAME) stable\" > /etc/apt/sources.list.d/docker.list"
  rodar "apt-get update -q && apt-get install -yq docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin"
fi
# Mover os dados do Docker só vale quando $BASE é um disco separado. Mover com containers no ar
# os faz "sumir" (ficam no lugar antigo); por isso o script recusa se houver algum.
if [[ -n "$DISCO" ]] && ! grep -q "$BASE/docker" /etc/docker/daemon.json 2>/dev/null; then
  if [[ $SIMULAR -eq 0 && -n "$(docker ps -aq 2>/dev/null)" ]]; then
    echo "há containers no Docker: não movo o data-root. Remova-os ou mova à mão."
  else
    rodar "mkdir -p /etc/docker $BASE/docker && printf '{\n  \"data-root\": \"$BASE/docker\"\n}\n' > /etc/docker/daemon.json"
    rodar "systemctl restart docker"
  fi
fi

passo "3. Tailscale"
# O SSH comum pela tailnet basta. O Tailscale SSH (--ssh) fica desligado: com a política padrão
# ele pede reautenticação no navegador e quebra o acesso automático dos scripts.
command -v tailscale >/dev/null || rodar "curl -fsSL https://tailscale.com/install.sh | sh"
if [[ $SIMULAR -eq 0 ]] && tailscale status >/dev/null 2>&1; then
  echo "já conectado: $(tailscale status --self --peers=false | head -1)"
else
  rodar "tailscale up"
  echo "   (abra o link que aparecer e autorize a máquina na sua conta do Tailscale)"
fi

passo "4. $USUARIO no grupo docker"
id -nG "$USUARIO" 2>/dev/null | grep -qw docker && echo "já está" || rodar "usermod -aG docker $USUARIO"

passo "5. Pasta de dados do OpenBot"
rodar "mkdir -p $BASE/openbot-data && chown 1000:1000 $BASE/openbot-data && chmod 700 $BASE/openbot-data"
rodar "chown $USUARIO: $BASE"

passo "Pronto"
echo "No Mac, com o Tailscale ligado:   ssh $USUARIO@$(hostname) 'docker ps'"
echo "(o grupo docker vale a partir do próximo login de $USUARIO)"
