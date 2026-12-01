#!/usr/bin/env bash
# Prévia renderizada de um .excalidraw, com exportação opcional para PNG e SVG.
#
#   previa.sh <arquivo.excalidraw>       imprime a URL da prévia
#   previa.sh --parar                    para o servidor
#
# Abrir a URL com ?exportar=1 grava <arquivo>.png (escala 2) e <arquivo>.svg ao lado do
# .excalidraw. O título da aba vira "pronto" ao renderizar e "exportado" depois de gravar.
# Porta: variável PORTA (padrão 8765).
set -euo pipefail
PORTA="${PORTA:-8765}"
AQUI="$(cd "$(dirname "$0")" && pwd)"
if [[ "${1:-}" == "--parar" ]]; then
  pkill -f "servidor.py .* $PORTA " && echo "prévia parada" || echo "nenhuma prévia rodando"
  exit 0
fi
ARQ="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
BASE="${ARQ%.excalidraw}"
DIR="${TMPDIR:-/tmp}/previa-desenho-$PORTA"
mkdir -p "$DIR"
cp "$ARQ" "$DIR/scene.json"
cat > "$DIR/index.html" <<'HTML'
<!doctype html><html><head><meta charset="utf-8"><title>prévia</title></head>
<body style="margin:0;background:#fff"><div id="estado">renderizando…</div>
<script type="module">
const mod = await import("https://esm.sh/@excalidraw/excalidraw@0.17.6?deps=react@18.2.0,react-dom@18.2.0");
const m = typeof mod.exportToSvg === "function" ? mod : mod.default;
try {
  const cena = await (await fetch("scene.json?" + Date.now())).json();
  const r = m.restore(cena, null, null);
  const appState = { ...r.appState, exportBackground: true, viewBackgroundColor: "#ffffff" };
  const svg = await m.exportToSvg({ elements: r.elements, files: {}, appState, exportPadding: 20 });
  svg.style.width = "100%"; svg.style.height = "auto";
  document.getElementById("estado").replaceWith(svg);
  document.title = "pronto";
  if (new URLSearchParams(location.search).has("exportar")) {
    const png = await m.exportToBlob({ elements: r.elements, files: {}, mimeType: "image/png",
      appState: { ...appState, exportScale: 2 }, exportPadding: 20 });
    await fetch("/salvar/png", { method: "POST", body: png });
    await fetch("/salvar/svg", { method: "POST", body: svg.outerHTML });
    document.title = "exportado";
  }
} catch (e) { document.body.textContent = "ERRO: " + e; document.title = "erro"; }
</script></body></html>
HTML
pkill -f "servidor.py .* $PORTA " 2>/dev/null || true
nohup python3 "$AQUI/servidor.py" "$DIR" "$PORTA" "$BASE" >/dev/null 2>&1 &
sleep 1
echo "http://localhost:$PORTA/"
