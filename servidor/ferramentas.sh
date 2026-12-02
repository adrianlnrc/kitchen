#!/usr/bin/env bash
# Fase 2: ferramentas dos agentes DENTRO do container do OpenBot, em /data/.local (sobrevive a
# atualizações do container; o que vai fora de /data some). Pode rodar de novo.
#
#   docker exec openbot bash -s < ferramentas.sh
#
# Instala: Node LTS 22 (node, npm, npx) e GitHub CLI (gh). Clona ou atualiza o kitchen em
# /data/kitchen e liga as skills da cozinha em /data/.claude/skills.
set -euo pipefail
L="$HOME/.local"; mkdir -p "$L/bin" "$L/opt"
arch=$(uname -m); case "$arch" in x86_64) na=x64; ga=amd64 ;; aarch64) na=arm64; ga=arm64 ;; esac

echo "── Node"
nv=$(curl -fsSL https://nodejs.org/dist/index.json | python3 -c "import json,sys; print([r['version'] for r in json.load(sys.stdin) if r['version'].startswith('v22.') and r['lts']][0])")
if [[ "$("$L/bin/node" --version 2>/dev/null)" != "$nv" ]]; then
  curl -fsSL "https://nodejs.org/dist/$nv/node-$nv-linux-$na.tar.xz" | tar xJ -C "$L/opt"
  rm -rf "$L/opt/node" && mv "$L/opt/node-$nv-linux-$na" "$L/opt/node"
  for b in node npm npx; do ln -sf "$L/opt/node/bin/$b" "$L/bin/$b"; done
fi
node --version

echo "── gh"
gv=$(curl -fsSL https://api.github.com/repos/cli/cli/releases/latest | python3 -c "import json,sys; print(json.load(sys.stdin)['tag_name'].lstrip('v'))")
if ! gh --version 2>/dev/null | grep -q " $gv "; then
  curl -fsSL "https://github.com/cli/cli/releases/download/v$gv/gh_${gv}_linux_$ga.tar.gz" | tar xz -C "$L/opt"
  rm -rf "$L/opt/gh" && mv "$L/opt/gh_${gv}_linux_$ga" "$L/opt/gh"
  ln -sf "$L/opt/gh/bin/gh" "$L/bin/gh"
fi
gh --version | head -1

echo "── kitchen"
if [[ -d "$HOME/kitchen/.git" ]]; then git -C "$HOME/kitchen" pull -q --ff-only; else git clone -q https://github.com/adrianlnrc/kitchen "$HOME/kitchen"; fi
git -C "$HOME/kitchen" log --oneline -1
CLAUDE_SKILLS_DIR="$HOME/.claude/skills" "$HOME/kitchen/cli/instalar-cozinha" | grep -v "^$" | head -5
