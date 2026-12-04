#!/usr/bin/env bash
# Fase 2: ferramentas dos agentes DENTRO do container do OpenBot, em /data/.local (sobrevive a
# atualizações do container; o que vai fora de /data some). Pode rodar de novo.
#
#   docker exec -i -u openbot openbot bash -s < ferramentas.sh
#
# Instala: Node LTS 22 (node, npm, npx), GitHub CLI (gh), Chrome headless (para as provas de tela,
# exportado em CHROME_BIN para os agentes) e, para o estúdio, FFmpeg, yt-dlp e HyperFrames (com o
# Parakeet e o Kokoro locais). Clona ou atualiza o kitchen em /data/kitchen e liga as skills da
# cozinha em /data/.claude/skills.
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

echo "── Chrome headless"
# Chrome for Testing (canal Stable), versão "headless shell": roda sem tela e sem root.
read -r cv cu < <(curl -fsSL https://googlechromelabs.github.io/chrome-for-testing/last-known-good-versions-with-downloads.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin)['channels']['Stable']; print(d['version'], [x['url'] for x in d['downloads']['chrome-headless-shell'] if x['platform']=='linux64'][0])")
if ! "$L/bin/chrome" --version 2>/dev/null | grep -q " $cv"; then
  t=$(mktemp -d); curl -fsSLo "$t/c.zip" "$cu"
  python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$t/c.zip" "$t"
  rm -rf "$L/opt/chrome" && mv "$t/chrome-headless-shell-linux64" "$L/opt/chrome" && rm -rf "$t"
  chmod +x "$L/opt/chrome/chrome-headless-shell"
  ln -sf "$L/opt/chrome/chrome-headless-shell" "$L/bin/chrome"
fi
"$L/bin/chrome" --version
# Os agentes (Claude Code) recebem CHROME_BIN pelo settings.json global.
python3 - "$HOME/.claude/settings.json" "$L/bin/chrome" <<'PY'
import json, os, sys
p, chrome = sys.argv[1], sys.argv[2]
s = json.load(open(p)) if os.path.exists(p) else {}
s.setdefault("env", {})["CHROME_BIN"] = chrome
json.dump(s, open(p, "w"), indent=2, ensure_ascii=False)
PY

echo "── FFmpeg (estúdio)"
# Build estático do BtbN (linkado na página de downloads do ffmpeg.org), versão estável mais nova.
read -r fv fu < <(curl -fsSL https://api.github.com/repos/BtbN/FFmpeg-Builds/releases/latest | python3 -c "
import json,re,sys
a=[x for x in json.load(sys.stdin)['assets'] if re.fullmatch(r'ffmpeg-n[\d.]+-latest-linux64-gpl-[\d.]+\.tar\.xz', x['name'])]
a.sort(key=lambda x: [int(n) for n in re.search(r'gpl-([\d.]+)\.tar', x['name']).group(1).split('.')])
print(re.search(r'gpl-([\d.]+)\.tar', a[-1]['name']).group(1), a[-1]['browser_download_url'])")
if ! "$L/bin/ffmpeg" -version 2>/dev/null | head -1 | grep -q "n$fv"; then
  t=$(mktemp -d); curl -fsSL "$fu" | tar xJ -C "$t"
  rm -rf "$L/opt/ffmpeg" && mv "$t"/ffmpeg-* "$L/opt/ffmpeg" && rm -rf "$t"
  for b in ffmpeg ffprobe; do ln -sf "$L/opt/ffmpeg/bin/$b" "$L/bin/$b"; done
fi
ffmpeg -version | head -1

echo "── yt-dlp (estúdio: só para estudar referências)"
yv=$(curl -fsSL https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest | python3 -c "import json,sys; print(json.load(sys.stdin)['tag_name'])")
if [[ "$("$L/bin/yt-dlp" --version 2>/dev/null)" != "$yv" ]]; then
  curl -fsSLo "$L/bin/yt-dlp" "https://github.com/yt-dlp/yt-dlp/releases/download/$yv/yt-dlp_linux"
  chmod +x "$L/bin/yt-dlp"
fi
yt-dlp --version

echo "── HyperFrames (estúdio)"
# CLI fixada (vídeo a partir de HTML: legendas, transcrição, render) e as skills do repositório
# oficial em $L/opt/hyperframes/skills, que o editor de vídeo lê direto (não vira skill local).
HF="${HYPERFRAMES_VERSAO:-0.10.11}"
if [[ "$("$L/bin/hyperframes" --version 2>/dev/null)" != *"$HF"* ]]; then
  npm install -g -s --prefix "$L" "hyperframes@$HF"
fi
hyperframes --version
if [[ -d "$L/opt/hyperframes/.git" ]]; then git -C "$L/opt/hyperframes" pull -q --ff-only
else git clone -q --depth 1 https://github.com/heygen-com/hyperframes "$L/opt/hyperframes"; fi
ls "$L/opt/hyperframes/skills" | tr '\n' ' '; echo
# Nada sai do servidor por padrão: telemetria desligada, transcrição (Parakeet) e voz (Kokoro) locais.
hyperframes telemetry disable >/dev/null
hyperframes models list | grep -q '^parakeet .*installed' || hyperframes models install parakeet
# O Kokoro (tts) roda num Python à parte; o container não tem ensurepip, daí o get-pip.
PY="$L/opt/estudio-py"
if ! "$PY/bin/python" -c "import kokoro_onnx, soundfile" 2>/dev/null; then
  python3 -m venv --without-pip "$PY"
  curl -fsSL https://bootstrap.pypa.io/get-pip.py | "$PY/bin/python" - -q
  "$PY/bin/python" -m pip install -q kokoro-onnx soundfile
fi
python3 - "$HOME/.claude/settings.json" "$PY/bin/python" <<'PY'
import json, sys
p, py = sys.argv[1], sys.argv[2]
s = json.load(open(p))
s.setdefault("env", {})["HYPERFRAMES_PYTHON"] = py
json.dump(s, open(p, "w"), indent=2, ensure_ascii=False)
PY

echo "── kitchen"
if [[ -d "$HOME/kitchen/.git" ]]; then git -C "$HOME/kitchen" pull -q --ff-only; else git clone -q https://github.com/adrianlnrc/kitchen "$HOME/kitchen"; fi
git -C "$HOME/kitchen" log --oneline -1
CLAUDE_SKILLS_DIR="$HOME/.claude/skills" "$HOME/kitchen/cli/instalar-cozinha" | grep -v "^$" | head -5
