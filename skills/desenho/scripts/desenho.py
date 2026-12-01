#!/usr/bin/env python3
"""Gera um arquivo .excalidraw a partir de uma especificação JSON e confere o layout.

Uso:
    desenho.py <spec.json> <saida.excalidraw>

O trabalho mecânico fica aqui: posição das setas presas às caixas, texto centrado,
cores, ids e a conferência de sobreposição. O agente só escreve a especificação
(o que desenhar e onde). Formato em ../FORMATO.md.

Sai com código 0 quando gerou sem avisos, 2 quando gerou com avisos de layout.
"""
import json
import random
import sys

CORES = {
    "azul": "#a5d8ff", "verde": "#b2f2bb", "amarelo": "#ffec99", "vermelho": "#ffc9c9",
    "roxo": "#d0bfff", "laranja": "#ffd8a8", "cinza": "#e9ecef", "branco": "#ffffff",
    "transparente": "transparent",
}
TRACOS = {"preto": "#1e1e1e", "vermelho": "#e03131", "azul": "#1971c2", "verde": "#2f9e44",
          "cinza": "#868e96", "roxo": "#7048e8"}
LARG_CHAR = 0.62   # largura média de um caractere na Excalifont, em relação ao tamanho da fonte
FOLGA_CAIXA = 12   # distância mínima entre um rótulo e qualquer caixa
FOLGA_SETA = 12    # distância mínima entre um rótulo e qualquer seta
ALT_LINHA = 1.25

rnd = random.Random(42)
SEGMENTOS = []   # trechos de todas as setas, em coordenadas absolutas
els = []
avisos = []


def novo(tipo, x, y, w, h, **kw):
    e = {
        "type": tipo, "id": kw.get("id") or f"{tipo}-{len(els)}", "x": x, "y": y,
        "width": w, "height": h, "angle": 0,
        "strokeColor": kw.get("traco", "#1e1e1e"), "backgroundColor": kw.get("fundo", "transparent"),
        "fillStyle": "solid", "strokeWidth": kw.get("espessura", 2),
        "strokeStyle": kw.get("estilo", "solid"), "roughness": 1, "opacity": 100,
        "groupIds": [], "frameId": None,
        "roundness": {"type": 3} if tipo == "rectangle" else ({"type": 2} if tipo == "arrow" else None),
        "seed": rnd.randint(1, 2**31), "version": 1, "versionNonce": rnd.randint(1, 2**31),
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False,
    }
    els.append(e)
    return e


def medir(texto, tam):
    linhas = texto.split("\n")
    return max(len(l) for l in linhas) * tam * LARG_CHAR, len(linhas) * tam * ALT_LINHA


def texto(x, y, s, tam=20, cor="#1e1e1e", container=None, largura=None, alinhar="left"):
    w, h = medir(s, tam)
    if not container:
        w = w * 1.08 + 12   # texto solto: sobra de largura para não cortar a última letra
    e = novo("text", x, y, largura or w, h, traco=cor)
    e.update(text=s, originalText=s, fontSize=tam, fontFamily=5, textAlign=alinhar,
             verticalAlign="middle" if container else "top", containerId=container,
             lineHeight=ALT_LINHA, autoResize=True)
    return e


def caixa(n):
    tam = n.get("fonte", 18)
    r = novo("rectangle", n["x"], n["y"], n["w"], n["h"], id=n["id"],
             fundo=CORES.get(n.get("cor", "branco"), n.get("cor")),
             estilo="dashed" if n.get("tracejada") else "solid")
    if n.get("texto"):
        tw, th = medir(n["texto"], tam)
        if tw > n["w"] - 16:
            avisos.append(f"texto da caixa '{n['id']}' ({tw:.0f}px) não cabe na largura {n['w']}: aumente w ou a quebre em linhas")
        if th > n["h"] - 8:
            avisos.append(f"texto da caixa '{n['id']}' ({th:.0f}px) não cabe na altura {n['h']}")
        t = texto(n["x"] + 8, n["y"] + (n["h"] - th) / 2, n["texto"], tam, container=r["id"],
                  largura=n["w"] - 16, alinhar="center")
        r["boundElements"].append({"type": "text", "id": t["id"]})
    return r


def quadro(f):
    novo("rectangle", f["x"], f["y"], f["w"], f["h"], fundo="#f8f9fa", traco="#868e96",
         estilo="dashed", espessura=1)
    texto(f["x"] + 16, f["y"] + 10, f["titulo"], f.get("fonte", 24))


def ancora(n, lado):
    x, y, w, h = n["x"], n["y"], n["w"], n["h"]
    return {"direita": (x + w, y + h / 2), "esquerda": (x, y + h / 2),
            "cima": (x + w / 2, y), "baixo": (x + w / 2, y + h)}[lado]


def lado_auto(a, b):
    ax, ay = a["x"] + a["w"] / 2, a["y"] + a["h"] / 2
    bx, by = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
    if abs(bx - ax) * a["h"] >= abs(by - ay) * a["w"]:
        return ("direita", "esquerda") if bx > ax else ("esquerda", "direita")
    return ("baixo", "cima") if by > ay else ("cima", "baixo")


def seta(s, nos):
    a, b = nos[s["de"]], nos[s["para"]]
    la, lb = lado_auto(a, b)
    la, lb = s.get("lado_de", la), s.get("lado_para", lb)
    x1, y1 = ancora(a, la)
    x2, y2 = ancora(b, lb)
    if "desloca_de" in s:   # move a ponta ao longo do lado, para separar setas paralelas
        d = s["desloca_de"]; x1, y1 = (x1 + d, y1) if la in ("cima", "baixo") else (x1, y1 + d)
    if "desloca_para" in s:
        d = s["desloca_para"]; x2, y2 = (x2 + d, y2) if lb in ("cima", "baixo") else (x2, y2 + d)
    pontos = [(x1, y1)] + [tuple(p) for p in s.get("via", [])] + [(x2, y2)]
    rel = [[px - x1, py - y1] for px, py in pontos]
    xs = [p[0] for p in rel]; ys = [p[1] for p in rel]
    cor = TRACOS.get(s.get("cor", "preto"), s.get("cor"))
    e = novo("arrow", x1, y1, max(xs) - min(xs), max(ys) - min(ys), traco=cor,
             estilo="dashed" if s.get("tracejada") else "solid")
    e.update(points=rel, lastCommittedPoint=None, startArrowhead=None, endArrowhead="arrow",
             elbowed=False,
             startBinding={"elementId": a["id"], "focus": 0, "gap": 1},
             endBinding={"elementId": b["id"], "focus": 0, "gap": 1})
    SEGMENTOS.extend(zip(pontos, pontos[1:]))
    a["_el"]["boundElements"].append({"type": "arrow", "id": e["id"]})
    b["_el"]["boundElements"].append({"type": "arrow", "id": e["id"]})
    if s.get("rotulo"):
        # rótulo no meio do trecho mais longo: acima se horizontal, à direita se vertical
        segs = list(zip(pontos, pontos[1:]))
        (sx1, sy1), (sx2, sy2) = max(segs, key=lambda q: abs(q[1][0] - q[0][0]) + abs(q[1][1] - q[0][1]))
        tam = s.get("fonte", 14)
        tw, th = medir(s["rotulo"], tam)
        mx, my = (sx1 + sx2) / 2, (sy1 + sy2) / 2
        lx, ly = (mx - tw / 2, my - th - FOLGA_SETA - 4) if abs(sx2 - sx1) >= abs(sy2 - sy1) else (mx + FOLGA_SETA + 6, my - th / 2)
        if "rotulo_em" in s:
            lx, ly = s["rotulo_em"]
        t = texto(lx, ly, s["rotulo"], tam, cor=cor if cor != "#1e1e1e" else "#495057")
        t["_rotulo"] = True
    return e


def sobrepoe(a, b, folga=2):
    return not (a[0] + a[2] <= b[0] + folga or b[0] + b[2] <= a[0] + folga or
                a[1] + a[3] <= b[1] + folga or b[1] + b[3] <= a[1] + folga)


def cruza(seg, ret, folga):
    """True se o trecho passa a menos de `folga` px do retângulo (amostrado a cada 2 px)."""
    (x1, y1), (x2, y2) = seg
    rx, ry, rw, rh = ret[0] - folga, ret[1] - folga, ret[2] + 2 * folga, ret[3] + 2 * folga
    passos = max(1, int(max(abs(x2 - x1), abs(y2 - y1)) / 2))
    for i in range(passos + 1):
        px, py = x1 + (x2 - x1) * i / passos, y1 + (y2 - y1) * i / passos
        if rx <= px <= rx + rw and ry <= py <= ry + rh:
            return True
    return False


def conferir(nos):
    caixas = [(n["id"], (n["x"], n["y"], n["w"], n["h"])) for n in nos.values()]
    for i, (ia, ra) in enumerate(caixas):
        for ib, rb in caixas[i + 1:]:
            dentro = (ra[0] <= rb[0] and ra[1] <= rb[1] and ra[0] + ra[2] >= rb[0] + rb[2] and ra[1] + ra[3] >= rb[1] + rb[3]) or \
                     (rb[0] <= ra[0] and rb[1] <= ra[1] and rb[0] + rb[2] >= ra[0] + ra[2] and rb[1] + rb[3] >= ra[1] + ra[3])
            if sobrepoe(ra, rb) and not dentro:
                avisos.append(f"caixas '{ia}' e '{ib}' se sobrepõem")
    rotulos = [e for e in els if e.get("_rotulo")]
    for r in rotulos:
        rr = (r["x"], r["y"], r["width"], r["height"])
        com_folga = (rr[0] - FOLGA_CAIXA, rr[1] - FOLGA_CAIXA, rr[2] + 2 * FOLGA_CAIXA, rr[3] + 2 * FOLGA_CAIXA)
        for nid, rn in caixas:
            dentro = rn[0] <= rr[0] and rn[1] <= rr[1] and rn[0] + rn[2] >= rr[0] + rr[2] and rn[1] + rn[3] >= rr[1] + rr[3]
            if sobrepoe(com_folga, rn, folga=0) and not dentro:
                avisos.append(f"rótulo '{r['text']}' a menos de {FOLGA_CAIXA}px da caixa '{nid}': afaste as caixas ou use rotulo_em")
        if any(cruza(seg, rr, FOLGA_SETA) for seg in SEGMENTOS):
            avisos.append(f"rótulo '{r['text']}' encosta numa seta: use rotulo_em para tirá-lo do caminho")
    for i, a in enumerate(rotulos):
        for b in rotulos[i + 1:]:
            if sobrepoe((a["x"], a["y"], a["width"], a["height"]), (b["x"], b["y"], b["width"], b["height"])):
                avisos.append(f"rótulos '{a['text']}' e '{b['text']}' se sobrepõem")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    if spec.get("titulo"):
        texto(spec.get("titulo_x", 40), spec.get("titulo_y", -90), spec["titulo"], 36)
    if spec.get("subtitulo"):
        texto(spec.get("titulo_x", 40), spec.get("titulo_y", -90) + 50, spec["subtitulo"], 18, cor="#495057")
    for f in spec.get("quadros", []):
        quadro(f)
    nos = {}
    for n in spec.get("caixas", []):
        if n["id"] in nos:
            sys.exit(f"id repetido: {n['id']}")
        n["_el"] = caixa(n)
        nos[n["id"]] = n
    for t in spec.get("textos", []):
        texto(t["x"], t["y"], t["texto"], t.get("tamanho", 16), cor=TRACOS.get(t.get("cor", "preto"), t.get("cor")))
    for s in spec.get("setas", []):
        for k in ("de", "para"):
            if s[k] not in nos:
                sys.exit(f"seta aponta para caixa inexistente: {s[k]}")
        seta(s, nos)
    conferir(nos)
    for e in els:
        e.pop("_rotulo", None)
    doc = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com", "elements": els,
           "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None}, "files": {}}
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
    print(f"gerado: {sys.argv[2]} ({len(els)} elementos)")
    for a in avisos:
        print("AVISO:", a)
    sys.exit(2 if avisos else 0)


if __name__ == "__main__":
    main()
