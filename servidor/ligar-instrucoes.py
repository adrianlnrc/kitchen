#!/usr/bin/env python3
"""Liga cada agente da brigada à cozinha. Roda DENTRO do container do OpenBot:

    docker exec -i openbot python3 - < ligar-instrucoes.py

O OpenBot inicia o Claude Code com `--setting-sources=project,local`: o que vale é a pasta do
agente, não `/data/.claude` (usuário). Por isso, na pasta de cada agente da brigada:

- `CLAUDE.md` importa /data/kitchen/agentes/README.md e o arquivo do papel. O Claude Code relê os
  imports (@caminho) a cada mensagem.
- `.claude/settings.json` liga o pstack, instalado em /data/.claude/plugins.
- Das skills do Matt Pocock, só o `grilling`, e só no Contexto: um link para a pasta dela no plugin
  (o plugin inteiro fica desligado).
- `.claude/skills/<nome>` é um link para cada skill da cozinha em /data/kitchen/skills.

O papel vem da descrição do agente no OpenBot (que cita /data/kitchen/agentes/<papel>.md), então o
apelido do agente pode mudar. Pode rodar de novo; o timer de servidor/atualizar-kitchen.sh roda
depois de cada pull.
"""
import json
import re
import sqlite3
from pathlib import Path

KIT = Path("/data/kitchen")
USUARIO = Path("/data/.claude/settings.json")
PAPEIS = ("contexto", "chef", "dev", "verificador")
MODELO = """# {nome} · cozinha

Arquivo gerado por `{kit}/servidor/ligar-instrucoes.py`. Não edite aqui: mude `{kit}/agentes/` por PR no
`kitchen`; o servidor puxa sozinho a cada 5 min.

@{kit}/agentes/README.md
@{kit}/agentes/{papel}.md
"""


def escreve(alvo: Path, texto: str) -> bool:
    if alvo.exists() and alvo.read_text() == texto:
        return False
    alvo.write_text(texto)
    alvo.chmod(0o600)
    return True


PSTACK, MATT = "pstack@cursor-plugins", "mattpocock-skills@claude-plugins-official"
# Skills do Matt Pocock que cada papel recebe, como link. Papel fora daqui não recebe nenhuma.
MATT_POR_PAPEL = {"contexto": {"grilling"}}


def skills_do_plugin(chave: str) -> dict[str, Path]:
    inst = json.loads(Path("/data/.claude/plugins/installed_plugins.json").read_text())
    pasta = Path(inst["plugins"][chave][0]["installPath"]) / "skills"
    return {f.parent.name: f.parent for f in pasta.rglob("SKILL.md")}


def liga_plugins(ws: Path) -> bool:
    usuario = json.loads(USUARIO.read_text()) if USUARIO.exists() else {}
    alvo = ws / ".claude" / "settings.json"
    novo = json.loads(alvo.read_text()) if alvo.exists() else {}
    novo["extraKnownMarketplaces"] = usuario.get("extraKnownMarketplaces", {})
    novo["enabledPlugins"] = {PSTACK: True, MATT: False}
    novo.pop("skillOverrides", None)
    alvo.parent.mkdir(parents=True, exist_ok=True)
    return escreve(alvo, json.dumps(novo, indent=2, ensure_ascii=False) + "\n")


def liga_skills(ws: Path, papel: str) -> list[str]:
    pasta = ws / ".claude" / "skills"
    pasta.mkdir(parents=True, exist_ok=True)
    feitos = []
    cozinha = {p.name: p for p in (KIT / "skills").iterdir() if (p / "SKILL.md").is_file()}
    matt = skills_do_plugin(MATT)
    cozinha |= {n: matt[n] for n in MATT_POR_PAPEL.get(papel, ()) if n in matt}
    for nome, origem in cozinha.items():
        link = pasta / nome
        if link.is_symlink() and link.resolve() == origem.resolve():
            continue
        if link.exists() and not link.is_symlink():
            print(f"  AVISO: {link} existe e não é da cozinha; não mexi")
            continue
        link.unlink(missing_ok=True)
        link.symlink_to(origem)
        feitos.append(nome)
    # Link para skill apagada da cozinha.
    for link in pasta.iterdir():
        if not link.is_symlink() or link.name in cozinha:
            continue
        if str(link.readlink()).startswith((str(KIT / "skills"), "/data/.claude/plugins/")):
            link.unlink()
            feitos.append(f"-{link.name}")
    return feitos


db = sqlite3.connect("file:/data/.config/OpenBot/openbot.db?mode=ro", uri=True)
achados = set()
for agent_id, js in db.execute("select agent_id, agent_json from projection_agents"):
    a = json.loads(js)
    m = re.search(rf"{KIT}/agentes/({'|'.join(PAPEIS)})\.md", a.get("description", ""))
    if not m:
        continue
    papel, nome, ws = m.group(1), a["name"], Path(a["workspacePath"])
    for f in ("README.md", f"{papel}.md"):
        if not (KIT / "agentes" / f).is_file():
            raise SystemExit(f"ERRO: falta {KIT}/agentes/{f}")
    if (ws / "AGENTS.md").exists():
        print(f"AVISO {nome}: existe AGENTS.md, que o OpenBot lê antes do CLAUDE.md; não mexi")
        continue
    mudou = []
    if escreve(ws / "CLAUDE.md", MODELO.format(nome=nome, kit=KIT, papel=papel)):
        mudou.append("CLAUDE.md")
    if liga_plugins(ws):
        mudou.append("plugins")
    mudou += liga_skills(ws, papel)
    print(f"{nome} ({papel}): {', '.join(mudou) if mudou else 'em dia'}")
    achados.add(papel)
faltam = set(PAPEIS) - achados
if faltam:
    print("AVISO: papéis sem agente:", ", ".join(sorted(faltam)))
