"""Funções compartilhadas pelas CLIs da cozinha (sem dependências externas)."""
import hashlib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def hash_pasta(pasta: Path) -> str:
    """Hash do conteúdo de uma pasta: caminhos relativos + bytes, ignorando lixo do sistema."""
    h = hashlib.sha256()
    for arq in sorted(p for p in pasta.rglob("*") if p.is_file()):
        rel = arq.relative_to(pasta).as_posix()
        if rel.endswith(".DS_Store") or "__pycache__" in rel:
            continue
        h.update(rel.encode())
        h.update(b"\0")
        h.update(arq.read_bytes())
        h.update(b"\0")
    return h.hexdigest()[:16]


def ler_yaml(caminho: Path) -> dict:
    """Lê o subconjunto de YAML usado no cozinha.yaml: mapas, listas de escalares, comentários.

    Não suporta âncoras, blocos multilinha nem listas de mapas. Falha com mensagem clara em vez de
    adivinhar.
    """
    linhas = []
    for n, bruta in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        sem_coment = _tirar_comentario(bruta).rstrip()
        if sem_coment.strip():
            linhas.append((n, len(sem_coment) - len(sem_coment.lstrip()), sem_coment.strip()))
    valor, i = _bloco(linhas, 0, 0, caminho)
    if i != len(linhas):
        raise ValueError(f"{caminho}:{linhas[i][0]}: indentação inesperada")
    return valor or {}


def _tirar_comentario(s: str) -> str:
    aspas = None
    for i, c in enumerate(s):
        if c in "\"'" and aspas in (None, c):
            aspas = None if aspas else c
        elif c == "#" and not aspas and (i == 0 or s[i - 1].isspace()):
            return s[:i]
    return s


def _escalar(s: str):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    return {"true": True, "false": False, "null": None, "~": None}.get(s, s)


def _bloco(linhas, i, indent, caminho):
    if i >= len(linhas):
        return None, i
    if linhas[i][2].startswith("- "):
        lista = []
        while i < len(linhas) and linhas[i][1] == indent and linhas[i][2].startswith("- "):
            lista.append(_escalar(linhas[i][2][2:]))
            i += 1
        return lista, i
    mapa = {}
    while i < len(linhas) and linhas[i][1] == indent:
        n, _, txt = linhas[i]
        if ":" not in txt:
            raise ValueError(f"{caminho}:{n}: esperava 'chave: valor'")
        chave, resto = txt.split(":", 1)
        i += 1
        if resto.strip():
            mapa[chave.strip()] = _escalar(resto)
        elif i < len(linhas) and linhas[i][1] > indent:
            mapa[chave.strip()], i = _bloco(linhas, i, linhas[i][1], caminho)
        elif i < len(linhas) and linhas[i][1] == indent and linhas[i][2].startswith("- "):
            mapa[chave.strip()], i = _bloco(linhas, i, indent, caminho)
        else:
            mapa[chave.strip()] = None
    return mapa, i
