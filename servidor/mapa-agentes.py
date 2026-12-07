#!/usr/bin/env python3
"""Gera o mapa do OpenBot para o Adrian ver no Drive: o que cada agente carrega e onde ficam as pastas.
Roda DENTRO do container (o servidor/drive.sh chama antes de copiar):

    docker exec -u openbot openbot python3 /data/kitchen/servidor/mapa-agentes.py

Escreve em /data/OpenBot/Shared/mapa/ um README.md (índice, canais, MCP, pastas compartilhadas) e um
arquivo por agente em agentes/: instruções que o CLAUDE.md importa, skills e de onde vem cada uma,
plugins, servidores MCP, memórias, rotinas e as pastas do workspace.

Só lê: o banco do OpenBot em modo leitura e as pastas. Não copia código, segredo nem conteúdo de
arquivo de trabalho, só nomes e contagens. Só regrava o arquivo que mudou, para o Drive receber só a
mudança (o drive.sh não sobe arquivo com menos de 2 min).
"""
import json
import os
import re
import sqlite3
import zipfile
from pathlib import Path

BANCO = "file:/data/.config/OpenBot/openbot.db?mode=ro"
CONFIG = Path("/data/.config/OpenBot")
SHARED = Path("/data/OpenBot/Shared")
SAIDA = Path(os.environ.get("MAPA_SAIDA", SHARED / "mapa"))
PADRAO = {"openbot-data", "openbot-site-hosting", "openbot-skill-creator"}
AVISO = "_Gerado por `kitchen/servidor/mapa-agentes.py` a cada cópia do Drive. Não edite aqui._\n"


def grava(alvo: Path, texto: str) -> None:
    if alvo.exists() and alvo.read_text() == texto:
        return
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_text(texto)


def conta(pasta: Path, limite: int = 5000) -> str:
    n = 0
    for _, dirs, arquivos in os.walk(pasta):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
        n += len(arquivos)
        if n > limite:
            return f"mais de {limite} arquivos"
    return f"{n} arquivo{'s' * (n != 1)}"


def origem_da_skill(item: Path) -> str:
    if item.is_symlink():
        alvo = str(item.readlink())
        if alvo.startswith("/data/kitchen/skills/"):
            return "cozinha (link)"
        if alvo.startswith("/data/kitchen-dominios/"):
            return f"domínio privado `{alvo.split('/')[3]}` (link)"
        if alvo.startswith("/data/kitchen/dominios/"):
            return f"domínio `{alvo.split('/')[4]}` (link)"
        if "/plugins/" in alvo:
            return f"plugin `{alvo.split('/plugins/cache/')[-1].split('/')[1]}` (link)"
        return f"link para {alvo}"
    if item.name in PADRAO:
        return "padrão do OpenBot"
    return "instalada no agente (biblioteca ou própria)"


def skills(ws: Path) -> list[tuple[str, str]]:
    achadas = {}
    for base in (ws / ".claude" / "skills", ws / ".agents" / "skills"):
        for item in sorted(base.iterdir()) if base.is_dir() else []:
            if item.name.startswith("."):
                continue
            achadas.setdefault(item.name, origem_da_skill(item))
    return sorted(achadas.items(), key=lambda s: (s[1], s[0]))


def plugins(ws: Path) -> list[str]:
    f = ws / ".claude" / "settings.json"
    if not f.is_file():
        return []
    ligados = [k.split("@")[0] for k, v in json.loads(f.read_text()).get("enabledPlugins", {}).items() if v]
    inst = json.loads((Path("/data/.claude/plugins/installed_plugins.json")).read_text()).get("plugins", {})
    saida = []
    for nome in ligados:
        chave = next((k for k in inst if k.split("@")[0] == nome), None)
        pasta = Path(inst[chave][0]["installPath"]) / "skills" if chave else None
        n = len(list(pasta.rglob("SKILL.md"))) if pasta and pasta.is_dir() else 0
        saida.append(f"{nome} {inst[chave][0]['version'] if chave else ''} ({n} skills)".replace("  ", " "))
    return saida


def imports(ws: Path) -> list[str]:
    f = ws / "CLAUDE.md"
    return [l[1:].strip() for l in f.read_text().splitlines() if l.startswith("@")] if f.is_file() else []


def pastas(ws: Path) -> list[str]:
    linhas = []
    for p in sorted(ws.iterdir()):
        if p.name.startswith(".") or not p.is_dir():
            continue
        tipo = " · clone git" if (p / ".git").exists() else ""
        linhas.append(f"- `{p.name}/` — {conta(p)}{tipo}")
        if p.name == "worktrees":
            linhas += [f"  - `{w.name}/`" for w in sorted(p.iterdir()) if w.is_dir()]
    return linhas or ["- (nenhuma pasta)"]


def papel(desc: str) -> str:
    m = re.search(r"/data/kitchen(?:-[a-z]+)?/(agentes|times/[a-z0-9-]+)/([a-z0-9-]+)\.md", desc)
    if not m:
        return "fora da cozinha"
    return f"brigada · {m.group(2)}" if m.group(1) == "agentes" else f"time {m.group(1)[6:]} · {m.group(2)}"


def agenda(js: str) -> str:
    s = json.loads(js)
    return s.get("expression") or json.dumps(s, ensure_ascii=False)


db = sqlite3.connect(BANCO, uri=True)
agentes = sorted((json.loads(j) for (j,) in db.execute("select agent_json from projection_agents")),
                 key=lambda a: (papel(a.get("description", "")), a["name"]))
nomes = {a["id"]: a["name"] for a in agentes}

servidores = {i: n for i, n in db.execute("select mcp_server_id, name from projection_mcp_servers where enabled=1")}
acesso_f = CONFIG / "openbot-mcp-access-v1.json"
acesso = json.loads(acesso_f.read_text()).get("servers", {}) if acesso_f.is_file() else {}


def mcp_do(agent_id: str) -> list[str]:
    return [n for i, n in servidores.items() if i not in acesso or agent_id in acesso[i].get("agents", [])]


indice = ["# Mapa do OpenBot\n", AVISO,
          "\n## Agentes\n",
          "| Agente | Papel | Modelo | Skills | Memórias | Rotinas | MCP |",
          "|---|---|---|---|---|---|---|"]
for a in agentes:
    ws = Path(a["workspacePath"])
    sk = skills(ws)
    mem = db.execute("select origin, text from projection_agent_memories where agent_id=? order by created_at",
                     (a["id"],)).fetchall()
    rot = db.execute("select r.name, r.active, t.schedule_json from projection_agent_routines r "
                     "left join projection_routine_triggers t on t.routine_id=r.routine_id "
                     "where r.agent_id=? order by r.name", (a["id"],)).fetchall()
    mcp = mcp_do(a["id"])
    modelo = f"{a.get('provider', '')}/{a.get('model', '')}"
    proprias = [n for n, o in sk if o != "padrão do OpenBot"]
    indice.append(f"| [{a['name']}](<agentes/{a['name']}.md>) | {papel(a.get('description', ''))} | {modelo} | "
                  f"{', '.join(proprias) or '—'} | {len(mem)} | {len(rot)} | {', '.join(mcp) or '—'} |")

    doc = [f"# {a['name']}\n", AVISO,
           f"\n- **Papel:** {papel(a.get('description', ''))}",
           f"- **Modelo:** {modelo} (esforço {a.get('reasoningEffort') or 'padrão'})",
           f"- **Pasta:** `{ws}`",
           "\n## Instruções que carrega (CLAUDE.md)\n"]
    doc += [f"- `{i}`" for i in imports(ws)] or ["- (sem CLAUDE.md da cozinha: só a descrição do agente no app)"]
    doc += ["\n## Skills\n", "| Skill | De onde vem |", "|---|---|"]
    doc += [f"| `{n}` | {o} |" for n, o in sk] or ["| — | — |"]
    doc += ["\n## Plugins\n"] + ([f"- {p}" for p in plugins(ws)] or ["- nenhum"])
    doc += ["\n## Servidores MCP\n"] + ([f"- {m}" for m in mcp] or ["- nenhum"])
    doc += ["\n## Memórias\n"] + ([f"- ({o}) {t}" for o, t in mem] or ["- nenhuma"])
    doc += ["\n## Rotinas\n"] + ([f"- **{n}** — `{agenda(s) if s else 'sem horário'}`"
                                 f"{'' if ativo else ' (desligada)'}" for n, ativo, s in rot] or ["- nenhuma"])
    doc += ["\n## Pastas do workspace\n"] + pastas(ws)
    grava(SAIDA / "agentes" / f"{a['name']}.md", "\n".join(doc) + "\n")

indice += ["\n## Canais\n"]
for (j,) in db.execute("select channel_json from projection_channels"):
    c = json.loads(j)
    if c.get("archived"):
        continue
    membros = ", ".join(nomes.get(m["agentId"], m["agentId"]) for m in c.get("members", []))
    mem = db.execute("select text from projection_channel_memories where channel_id=?", (c["id"],)).fetchall()
    indice += [f"### {c['name']}\n", f"- **Título:** {c.get('title', '')}",
               f"- **Líder:** {nomes.get(c.get('leadAgentId'), '—')}", f"- **Membros:** {membros}",
               "- **Memórias do canal:**"] + [f"  - {t}" for (t,) in mem] + [""]

indice += ["## Servidores MCP\n"]
for i, n in sorted(servidores.items(), key=lambda s: s[1]):
    quem = ", ".join(nomes.get(x, x) for x in acesso[i].get("agents", [])) if i in acesso else "todos os agentes"
    indice.append(f"- **{n}:** {quem}")

indice += ["\n## Biblioteca de skills compartilhada\n"]
for d in sorted((CONFIG / "local-skills").glob("local-skill-*")):
    nome = d.name
    for z in sorted(d.glob("*/bundle.zip"))[-1:]:
        with zipfile.ZipFile(z) as arq:
            md = next((n for n in arq.namelist() if n.endswith("SKILL.md")), None)
            achado = re.search(r"^name:\s*(.+)$", arq.read(md).decode(), re.M) if md else None
            nome = achado.group(1).strip() if achado else nome
    indice.append(f"- {nome}")

indice += ["\n## Pastas compartilhadas (/data/OpenBot/Shared)\n"]
for p in sorted(SHARED.iterdir()):
    if p.is_dir() and p.name != "mapa":
        indice.append(f"- `{p.name}/` — {conta(p)}")
        indice += [f"  - `{q.name}/` — {conta(q)}" for q in sorted(p.iterdir()) if q.is_dir()]

grava(SAIDA / "README.md", "\n".join(indice) + "\n")
# Agente apagado no app: some do mapa.
for f in (SAIDA / "agentes").glob("*.md"):
    if f.stem not in {a["name"] for a in agentes}:
        f.unlink()

# O mesmo retrato em JSON, para a página "Finder da cozinha".
import runpy  # noqa: E402
runpy.run_path(str(Path(__file__).with_name("mapa-json.py")))
