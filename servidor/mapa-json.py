#!/usr/bin/env python3
"""Grava /data/OpenBot/Shared/mapa/mapa.json: tudo o que cada agente carrega, para a página "Finder da
cozinha" ler pelo conector do Google Drive (o drive.sh sobe a pasta mapa para Cozinha/Mapa).

Roda dentro do container, chamado pelo mapa-agentes.py. Só lê (banco do OpenBot em modo leitura e as
pastas); grava só nomes, contagens, memórias e rotinas, nunca conteúdo de arquivo de trabalho. Sem data
no arquivo: ele só muda quando algo mudou, e o Drive diz quando foi.
"""
import json, os, re, sqlite3, zipfile
from pathlib import Path

SAIDA = Path(os.environ.get("MAPA_SAIDA", "/data/OpenBot/Shared/mapa"))
db = sqlite3.connect("file:/data/.config/OpenBot/openbot.db?mode=ro", uri=True)
CONFIG = Path("/data/.config/OpenBot")
PADRAO = {"openbot-data", "openbot-site-hosting", "openbot-skill-creator"}
inst = json.loads(Path("/data/.claude/plugins/installed_plugins.json").read_text())["plugins"]
serv = {i: n for i, n in db.execute("select mcp_server_id,name from projection_mcp_servers where enabled=1")}
acesso = json.loads((CONFIG / "openbot-mcp-access-v1.json").read_text()).get("servers", {})

def origem(item):
    if item.is_symlink():
        a = str(item.readlink())
        if a.startswith("/data/kitchen/skills/"): return "cozinha", a
        if a.startswith("/data/kitchen/dominios/"): return "domínio " + a.split("/")[4], a
        if a.startswith("/data/kitchen-dominios/"): return "domínio privado " + a.split("/")[3], a
        if "/plugins/" in a: return "plugin " + a.split("/plugins/cache/")[-1].split("/")[1], a
        return "link", a
    return ("padrão OpenBot" if item.name in PADRAO else "do agente"), ""

def arvore(p, nivel=0, max_n=2):
    out = []
    try: filhos = sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except Exception: return out
    for f in filhos:
        if f.name.startswith(".") or f.name in ("node_modules",): continue
        if f.is_dir():
            n = 0
            for _, ds, fs in os.walk(f):
                ds[:] = [d for d in ds if d not in (".git", "node_modules")]
                n += len(fs)
                if n > 5000: break
            out.append({"n": f.name, "d": True, "c": n, "git": (f / ".git").exists(),
                        "f": arvore(f, nivel + 1, max_n) if nivel + 1 < max_n else []})
        else:
            out.append({"n": f.name, "d": False, "s": f.stat().st_size})
    return out[:60]

nomes = {}
agentes = []
for (j,) in db.execute("select agent_json from projection_agents"):
    a = json.loads(j); nomes[a["id"]] = a["name"]
for (j,) in db.execute("select agent_json from projection_agents"):
    a = json.loads(j); ws = Path(a["workspacePath"]); d = a.get("description", "")
    m = re.search(r"/data/kitchen(?:-[a-z]+)?/(agentes|times/[a-z0-9-]+)/([a-z0-9-]+)\.md", d)
    time = "Cozinha" if m and m.group(1) == "agentes" else (m.group(1)[6:].capitalize() if m else "Avulso")
    sk = {}
    for base in (ws / ".claude" / "skills", ws / ".agents" / "skills"):
        if base.is_dir():
            for it in sorted(base.iterdir()):
                if not it.name.startswith("."): sk.setdefault(it.name, origem(it))
    cm = ws / "CLAUDE.md"
    imports = [l[1:].strip() for l in cm.read_text().splitlines() if l.startswith("@")] if cm.is_file() else []
    st = ws / ".claude" / "settings.json"
    plugins = []
    if st.is_file():
        for k, v in json.loads(st.read_text()).get("enabledPlugins", {}).items():
            if v:
                c = next((x for x in inst if x.split("@")[0] == k.split("@")[0]), None)
                n = len(list((Path(inst[c][0]["installPath"]) / "skills").rglob("SKILL.md"))) if c else 0
                plugins.append({"n": k.split("@")[0], "v": inst[c][0]["version"] if c else "", "skills": n})
    mem = [{"o": o, "t": t} for o, t in db.execute("select origin,text from projection_agent_memories where agent_id=? order by created_at", (a["id"],))]
    rot = [{"n": n, "a": bool(at), "s": json.loads(s) if s else None, "i": i} for n, at, i, s in db.execute(
        "select r.name,r.active,r.instruction,t.schedule_json from projection_agent_routines r left join projection_routine_triggers t on t.routine_id=r.routine_id where r.agent_id=?", (a["id"],))]
    mcp = [n for i, n in serv.items() if i not in acesso or a["id"] in acesso[i].get("agents", [])]
    agentes.append({"id": a["id"], "nome": a["name"], "time": time, "papel": m.group(2) if m else "",
                    "provider": a.get("provider"), "modelo": a.get("model"), "esforco": a.get("reasoningEffort"),
                    "reservas": a.get("backupModels"), "descricao": d[:600], "imports": imports,
                    "skills": [{"n": k, "o": v[0], "alvo": v[1]} for k, v in sk.items()],
                    "plugins": plugins, "mcp": mcp, "memorias": mem, "rotinas": rot,
                    "pasta": str(ws), "workspace": arvore(ws)})
canais = []
for (j,) in db.execute("select channel_json from projection_channels"):
    c = json.loads(j)
    if c.get("archived"): continue
    canais.append({"nome": c["name"], "titulo": c.get("title"), "lider": nomes.get(c.get("leadAgentId")),
                   "membros": [nomes.get(m["agentId"]) for m in c.get("members", [])],
                   "memorias": [t for (t,) in db.execute("select text from projection_channel_memories where channel_id=?", (c["id"],))]})
bib = []
for d in sorted((CONFIG / "local-skills").glob("local-skill-*")):
    for z in sorted(d.glob("*/bundle.zip"))[-1:]:
        with zipfile.ZipFile(z) as arq:
            md = next((n for n in arq.namelist() if n.endswith("SKILL.md")), None)
            mm = re.search(r"^name:\s*(.+)$", arq.read(md).decode(), re.M) if md else None
            bib.append(mm.group(1).strip() if mm else d.name)
shared = arvore(Path("/data/OpenBot/Shared"), 0, 2)
mcps = [{"n": n, "quem": ([nomes.get(x, x) for x in acesso[i]["agents"]] if i in acesso else ["todos"])} for i, n in serv.items()]
texto = json.dumps({"agentes": agentes, "canais": canais, "biblioteca": bib, "shared": shared, "mcps": mcps,
                    "skill_learning": json.loads((CONFIG / "openbot-skill-learning-v1.json").read_text()).get("mode")},
                   ensure_ascii=False, sort_keys=True)
# mapa-dados.txt: o mesmo JSON em hexadecimal. O conector do Drive devolve texto "embelezado" (escapa
# #, _, *, <…), o que quebraria o JSON; hexadecimal só tem 0-9a-f e passa intacto.
for nome, conteudo in (("mapa.json", texto), ("mapa-dados.txt", texto.encode().hex())):
    alvo = SAIDA / nome
    if not alvo.exists() or alvo.read_text() != conteudo:
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo)
