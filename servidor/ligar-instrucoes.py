#!/usr/bin/env python3
"""Liga cada agente da brigada à cozinha. Roda DENTRO do container do OpenBot:

    docker exec -i openbot python3 - < ligar-instrucoes.py

O OpenBot inicia o Claude Code com `--setting-sources=project,local`: o que vale é a pasta do
agente, não `/data/.claude` (usuário). Por isso, na pasta de cada agente da brigada:

- `CLAUDE.md` importa o método do pstack que o papel usa (METODO_POR_PAPEL: poteto-mode no Chef e no
  Dev, princípios na Iris e no Bigode), /data/kitchen/agentes/README.md e o arquivo do papel. O
  Claude Code relê os imports (@caminho) a cada mensagem, então o bot não depende de lembrar.
- `.claude/settings.json` liga o pstack, instalado em /data/.claude/plugins.
- Das skills do Matt Pocock, só o `grilling`, e só no Contexto: um link para a pasta dela no plugin
  (o plugin inteiro fica desligado).
- `.claude/skills/<nome>` é um link para cada skill da cozinha em /data/kitchen/skills, menos as de
  SO_NO_MAC (o `desenho` é do Adrian, não da brigada).

Agente de um time à parte (descrição cita /data/kitchen/times/<time>/<papel>.md, ou o mesmo caminho
num repositório privado de PRIVADOS, como /data/kitchen-loja/times/loja/vitrine.md) recebe o
`CLAUDE.md`, que importa times/<time>/README.md e o arquivo do papel, os plugins desligados, as
skills de MATT_POR_PAPEL_TIME (o Chefe da startup: `grilling`) e um link para cada skill de domínio
que a tabela "Conhecimento de área" do README do time dá ao papel dele ("todos" vale para todos).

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
# Repositórios privados com times, clonados em /data/<nome> (servidor/atualizar-kitchen.sh).
PRIVADOS = ("kitchen-loja",)
RAIZES = "|".join(["kitchen", *PRIVADOS])
PAPEIS = ("contexto", "chef", "dev", "verificador")
MODELO = """# {nome} · cozinha

Arquivo gerado por `{kit}/servidor/ligar-instrucoes.py`. Não edite aqui: mude `{kit}/agentes/` por PR no
`kitchen`; o servidor puxa sozinho a cada 5 min.

## Método (pstack, de Lauren Tan)

Pasta do pstack: `{pstack}`. Os arquivos abaixo entram no seu contexto a cada mensagem.

{metodo}
## Regras da cozinha

Onde divergirem do método, valem estas: aprovação do Adrian é cartão, nunca "siga sem perguntar".

@{kit}/agentes/README.md
@{kit}/agentes/{papel}.md
"""
# O que cada papel da brigada carrega do pstack, relativo à pasta do plugin. Fábio e Jax trabalham em
# poteto-mode completo; a Iris e o Bigode recebem só os princípios do trabalho deles.
POTETO = ["docs/harness/claude-code.md", "skills/poteto-mode/SKILL.md"]
METODO_POR_PAPEL = {
    "chef": POTETO,
    "dev": POTETO + ["skills/poteto-mode/worker.md"],
    "contexto": ["skills/principle-attack-the-premise/SKILL.md",
                 "skills/principle-fix-root-causes/SKILL.md"],
    "verificador": ["skills/principle-prove-it-works/SKILL.md",
                    "skills/principle-attack-the-premise/SKILL.md"],
}
MODELO_TIME = """# {nome} · time {time}

Arquivo gerado por `{kit}/servidor/ligar-instrucoes.py`. Não edite aqui: mude `{raiz}/times/{time}/`
por PR no `{repo}`; o servidor puxa sozinho a cada 5 min.

@{raiz}/times/{time}/README.md
@{raiz}/times/{time}/{papel}.md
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
# O mesmo para os times à parte, por (time, papel). Eles não recebem as skills da cozinha.
MATT_POR_PAPEL_TIME = {("startup", "chefe"): {"grilling"}}
# Skills da cozinha que ficam só nas máquinas do Adrian (cli/instalar-cozinha), fora dos bots.
SO_NO_MAC = {"desenho"}
DOMINIOS = (KIT / "dominios", Path("/data/kitchen-dominios"))
ORIGENS = tuple(str(p) for p in (KIT / "skills", *DOMINIOS)) + ("/data/.claude/plugins/",)


def sem_acento(texto: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                   if unicodedata.category(c) != "Mn")


def dominios_do_papel(time: str, papel: str, raiz: Path = KIT) -> dict[str, Path]:
    """Skills da tabela "Conhecimento de área" de <raiz>/times/<time>/README.md que cabem ao papel."""
    readme = (raiz / "times" / time / "README.md").read_text()
    m = re.search(r"^## Conhecimento de área\n(.*?)(?=^## |\Z)", readme, re.M | re.S)
    achadas = {}
    for linha in (m.group(1).splitlines() if m else []):
        cols = [c.strip() for c in linha.strip().strip("|").split("|")]
        nome = re.match(r"`([a-z0-9-]+)`", cols[0]) if len(cols) == 3 else None
        if not nome:
            continue
        quem = {sem_acento(re.sub(r"\(.*?\)", "", q)).strip()
                for q in re.split(r"[,;]", cols[2])}
        if papel not in quem and papel.replace("-", " ") not in quem and "todos" not in quem:
            continue
        origem = next((d / cols[1] / nome.group(1) for d in DOMINIOS
                       if (d / cols[1] / nome.group(1) / "SKILL.md").is_file()), None)
        if origem is None:
            print(f"  AVISO: {time}/README.md cita {cols[1]}/{nome.group(1)}, que não existe")
            continue
        achadas[nome.group(1)] = origem
    return achadas


def skills_do_plugin(chave: str) -> dict[str, Path]:
    inst = json.loads(Path("/data/.claude/plugins/installed_plugins.json").read_text())
    pasta = Path(inst["plugins"][chave][0]["installPath"]) / "skills"
    return {f.parent.name: f.parent for f in pasta.rglob("SKILL.md")}


def pasta_do_plugin(chave: str) -> Path:
    inst = json.loads(Path("/data/.claude/plugins/installed_plugins.json").read_text())
    return Path(inst["plugins"][chave][0]["installPath"])


def claude_md(nome: str, papel: str) -> str:
    pstack = pasta_do_plugin(PSTACK)
    faltam = [r for r in METODO_POR_PAPEL[papel] if not (pstack / r).is_file()]
    if faltam:
        raise SystemExit(f"ERRO: o pstack em {pstack} não tem {', '.join(faltam)}")
    metodo = "".join(f"@{pstack / r}\n" for r in METODO_POR_PAPEL[papel])
    return MODELO.format(nome=nome, kit=KIT, papel=papel, pstack=pstack, metodo=metodo)


def liga_plugins(ws: Path, ligados: bool = True) -> bool:
    usuario = json.loads(USUARIO.read_text()) if USUARIO.exists() else {}
    alvo = ws / ".claude" / "settings.json"
    novo = json.loads(alvo.read_text()) if alvo.exists() else {}
    novo["extraKnownMarketplaces"] = usuario.get("extraKnownMarketplaces", {})
    novo["enabledPlugins"] = {PSTACK: ligados, MATT: False}
    novo.pop("skillOverrides", None)
    alvo.parent.mkdir(parents=True, exist_ok=True)
    return escreve(alvo, json.dumps(novo, indent=2, ensure_ascii=False) + "\n")


def liga_skills(ws: Path, papel: str, time: str | None = None, raiz: Path = KIT) -> list[str]:
    pasta = ws / ".claude" / "skills"
    pasta.mkdir(parents=True, exist_ok=True)
    feitos = []
    matt = skills_do_plugin(MATT)
    if time:
        cozinha = {n: matt[n] for n in MATT_POR_PAPEL_TIME.get((time, papel), ()) if n in matt}
        cozinha |= dominios_do_papel(time, papel, raiz)
    else:
        cozinha = {p.name: p for p in (KIT / "skills").iterdir()
                   if (p / "SKILL.md").is_file() and p.name not in SO_NO_MAC}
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
    # Link que a cozinha pôs e que saiu (skill apagada, papel sem ela na tabela, SO_NO_MAC).
    for link in pasta.iterdir():
        if not link.is_symlink() or link.name in cozinha:
            continue
        if str(link.readlink()).startswith(ORIGENS):
            link.unlink()
            feitos.append(f"-{link.name}")
    return feitos


def liga_time(a: dict, desc: str) -> None:
    """Agente de times/<time>/: CLAUDE.md com o README do time e o papel; plugins desligados."""
    achado = [(r, t, p) for r, t, p in
              re.findall(rf"/data/({RAIZES})/times/([a-z0-9-]+)/([a-z0-9-]+)\.md", desc) if p != "README"]
    if not achado:
        return
    repo, time, papel = achado[0]
    raiz = Path("/data") / repo
    nome, ws = a["name"], Path(a["workspacePath"])
    for f in ("README.md", f"{papel}.md"):
        if not (raiz / "times" / time / f).is_file():
            print(f"AVISO {nome}: falta {raiz}/times/{time}/{f}; não mexi")
            return
    if (ws / "AGENTS.md").exists():
        print(f"AVISO {nome}: existe AGENTS.md, que o OpenBot lê antes do CLAUDE.md; não mexi")
        return
    mudou = []
    texto = MODELO_TIME.format(nome=nome, kit=KIT, raiz=raiz, repo=repo, time=time, papel=papel)
    if escreve(ws / "CLAUDE.md", texto):
        mudou.append("CLAUDE.md")
    if liga_plugins(ws, ligados=False):
        mudou.append("plugins")
    mudou += liga_skills(ws, papel, time, raiz)
    print(f"{nome} (time {time}, {papel}): {', '.join(mudou) if mudou else 'em dia'}")


db = sqlite3.connect("file:/data/.config/OpenBot/openbot.db?mode=ro", uri=True)
achados = set()
for agent_id, js in db.execute("select agent_id, agent_json from projection_agents"):
    a = json.loads(js)
    desc = a.get("description", "")
    m = re.search(rf"{KIT}/agentes/({'|'.join(PAPEIS)})\.md", desc)
    if not m:
        liga_time(a, desc)
        continue
    papel, nome, ws = m.group(1), a["name"], Path(a["workspacePath"])
    for f in ("README.md", f"{papel}.md"):
        if not (KIT / "agentes" / f).is_file():
            raise SystemExit(f"ERRO: falta {KIT}/agentes/{f}")
    if (ws / "AGENTS.md").exists():
        print(f"AVISO {nome}: existe AGENTS.md, que o OpenBot lê antes do CLAUDE.md; não mexi")
        continue
    mudou = []
    if escreve(ws / "CLAUDE.md", claude_md(nome, papel)):
        mudou.append("CLAUDE.md")
    if liga_plugins(ws):
        mudou.append("plugins")
    mudou += liga_skills(ws, papel)
    print(f"{nome} ({papel}): {', '.join(mudou) if mudou else 'em dia'}")
    achados.add(papel)
faltam = set(PAPEIS) - achados
if faltam:
    print("AVISO: papéis sem agente:", ", ".join(sorted(faltam)))
