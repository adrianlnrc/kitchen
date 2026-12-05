#!/usr/bin/env python3
"""Empacota cada entrega do Editor para a página "Mesa de criativos" ler pelo conector do Google Drive.

Roda DENTRO do container (o servidor/drive.sh chama antes de copiar):

    docker exec -u openbot openbot python3 /data/kitchen/servidor/mesa-criativos.py

Para cada pasta `/data/OpenBot/Shared/estudio/entregas/<id>/` com `post.json`, grava ao lado um
`mesa.txt`: o post e as imagens reduzidas (thumb, camadas, quadros do animatic) num JSON em base64.
O conector do Drive devolve texto "embelezado" (põe barras e quebras), e base64 sobrevive a isso:
a página tira tudo o que não é base64 e decodifica. O drive.sh sobe a pasta para
`Cozinha/Estudio/entregas`.

Contrato da entrega (times/estudio/editor-de-video.md, "Entrega para a mesa"):
  post.json            id, titulo, canal, formato, variante, utm_content, texto, objetivo, pedido
  thumb.jpg|png        a capa
  camadas/fundo.*      opcional: o fundo da thumb, para ajustar na mesa
  camadas/recorte.png  opcional: a pessoa recortada (com transparência)
  quadros/*.jpg|png    o animatic: de 6 a 10 quadros, em ordem
  video.mp4            opcional: o vídeo (a mesa leva ao link do Drive)

Só regrava o mesa.txt quando algum arquivo da entrega mudou. Sai com 0 mesmo se uma entrega falhar
(avisa no fim).
"""
import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ENTREGAS = Path(os.environ.get("MESA_ENTREGAS", "/data/OpenBot/Shared/estudio/entregas"))
FFMPEG = os.environ.get("FFMPEG", "/data/.local/bin/ffmpeg")
LARGURA = {"thumb": 960, "fundo": 960, "recorte": 720, "quadro": 360}
IMAGEM = (".jpg", ".jpeg", ".png", ".webp")


def reduz(arq: Path, largura: int, png: bool) -> str:
    """Imagem reduzida em base64 (data URI). PNG só para o recorte, que precisa de transparência."""
    ext = ".png" if png else ".jpg"
    with tempfile.TemporaryDirectory() as t:
        saida = Path(t) / f"x{ext}"
        cmd = [FFMPEG, "-v", "error", "-y", "-i", str(arq), "-vf", f"scale='min({largura},iw)':-2"]
        cmd += [] if png else ["-q:v", "5"]
        r = subprocess.run(cmd + [str(saida)], capture_output=True, text=True, timeout=120)
        if r.returncode:
            raise RuntimeError(f"ffmpeg falhou em {arq.name}: {r.stderr.strip()[:200]}")
        tipo = "image/png" if png else "image/jpeg"
        return f"data:{tipo};base64," + base64.b64encode(saida.read_bytes()).decode()


def primeira(pasta: Path, nome: str) -> Path | None:
    return next((pasta / f"{nome}{e}" for e in IMAGEM if (pasta / f"{nome}{e}").is_file()), None)


def empacota(pasta: Path) -> dict:
    post = json.loads((pasta / "post.json").read_text())
    img = {}
    if t := primeira(pasta, "thumb"):
        img["thumb"] = reduz(t, LARGURA["thumb"], False)
    if f := primeira(pasta / "camadas", "fundo"):
        img["fundo"] = reduz(f, LARGURA["fundo"], False)
    if (pasta / "camadas" / "recorte.png").is_file():
        img["recorte"] = reduz(pasta / "camadas" / "recorte.png", LARGURA["recorte"], True)
    quadros = sorted(q for q in (pasta / "quadros").glob("*") if q.suffix.lower() in IMAGEM) \
        if (pasta / "quadros").is_dir() else []
    img["quadros"] = [reduz(q, LARGURA["quadro"], False) for q in quadros[:10]]
    post.setdefault("id", pasta.name)
    post["tem_video"] = (pasta / "video.mp4").is_file()
    return {"post": post, "imagens": img}


def mais_novo(pasta: Path) -> float:
    return max((p.stat().st_mtime for p in pasta.rglob("*") if p.is_file() and p.name != "mesa.txt"),
               default=0)


def main() -> int:
    falhas = []
    if not ENTREGAS.is_dir():
        return 0
    for pasta in sorted(p for p in ENTREGAS.iterdir() if (p / "post.json").is_file()):
        mesa = pasta / "mesa.txt"
        if mesa.is_file() and mesa.stat().st_mtime >= mais_novo(pasta):
            continue
        try:
            texto = base64.b64encode(json.dumps(empacota(pasta), ensure_ascii=False).encode()).decode()
            mesa.write_text(texto)
            print(f"mesa: {pasta.name} ({len(texto) // 1024} KB)")
        except Exception as e:  # uma entrega ruim não para as outras
            falhas.append(f"{pasta.name}: {e}")
    for f in falhas:
        print(f"AVISO {f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
