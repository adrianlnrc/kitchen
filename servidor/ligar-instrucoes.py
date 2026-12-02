#!/usr/bin/env python3
"""Liga cada agente da brigada às instruções da cozinha. Roda DENTRO do container do OpenBot:

    docker exec -i openbot python3 - < ligar-instrucoes.py

Escreve um CLAUDE.md na raiz do workspace de cada agente (Contexto, Chef, Dev, Verificador) que
importa /data/kitchen/agentes/README.md e o arquivo do papel. O Claude Code carrega o CLAUDE.md e os
imports (@caminho) em toda sessão, então o agente sempre tem as regras da cozinha, sem depender de
decidir ler um arquivo. Pode rodar de novo; o OpenBot mostra esse arquivo como "Instructions".
"""
import json
import sqlite3
from pathlib import Path

KIT = "/data/kitchen"
PAPEIS = {"Contexto": "contexto", "Chef": "chef", "Dev": "dev", "Verificador": "verificador"}
MODELO = """# {nome} · cozinha

Arquivo gerado por `{kit}/servidor/ligar-instrucoes.py`. Não edite aqui: mude `{kit}/agentes/` e
rode `git -C {kit} pull`.

@{kit}/agentes/README.md
@{kit}/agentes/{papel}.md
"""

db = sqlite3.connect("file:/data/.config/OpenBot/openbot.db?mode=ro", uri=True)
achados = set()
for agent_id, js in db.execute("select agent_id, agent_json from projection_agents"):
    a = json.loads(js)
    papel = PAPEIS.get(a.get("name"))
    if not papel:
        continue
    ws = Path(a["workspacePath"])
    for f in ("README.md", f"{papel}.md"):
        if not (Path(KIT) / "agentes" / f).is_file():
            raise SystemExit(f"ERRO: falta {KIT}/agentes/{f}")
    if (ws / "AGENTS.md").exists():
        print(f"AVISO {a['name']}: existe AGENTS.md, que o OpenBot lê antes do CLAUDE.md; não mexi")
        continue
    alvo = ws / "CLAUDE.md"
    texto = MODELO.format(nome=a["name"], kit=KIT, papel=papel)
    if alvo.exists() and alvo.read_text() == texto:
        print(f"em dia: {a['name']}")
    else:
        alvo.write_text(texto)
        alvo.chmod(0o600)
        print(f"escrito: {a['name']} -> {alvo}")
    achados.add(a["name"])
faltam = set(PAPEIS) - achados
if faltam:
    print("AVISO: agentes não encontrados:", ", ".join(sorted(faltam)))
