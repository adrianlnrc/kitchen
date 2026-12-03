# Implantação no desktop

Desktop Ubuntu Server 24.04 · Ryzen 5 3600 · 16 GB · SSD 120 GB · seg–sex 09h–22h. Na tailnet,
acessado do Mac por SSH comum. Scripts em [`servidor/`](../servidor/).
Acesso ao OpenBot pela **conta oficial** (openbot.run).

## Estado

| Fase | Quem | Estado (2026-12-02) |
|---|---|---|
| Remover o Rakazo | Claude | **feito**: containers, volumes, imagens, `tailscale serve`, pasta no desktop; a cópia do Mac foi para a Lixeira |
| 0. Preparar a máquina (`preparar.sh`) | Claude, com sudo | **feito**, sem `--disco` (ver "HD de 1 TB") |
| 1. Subir o OpenBot (`subir.sh`) | Claude | **feito**: versão 0.81.3, ~740 MB de RAM em repouso |
| 1b. Login na conta do OpenBot | **você** | **feito**; servidor chama-se `cozinha`; Claude conectado como provider |
| 2. Ferramentas dos agentes (`ferramentas.sh`) | Claude | **feito**: Node 22, `gh`, kitchen em `/data/kitchen`, skills ligadas, plugins pstack e mattpocock-skills |
| 3. Contas e acessos | **você** | **feito**: Claude conectado como provider; `gh` logado como a conta bot, `kitchen-dominios` clonado em `/data/kitchen-dominios` |
| 4. A brigada | importação + `ligar-instrucoes.py` | **feito**: 4 agentes e canal Cozinha; cada workspace tem um `CLAUDE.md` que importa `agentes/` |
| 5. Primeira volta | a cozinha | issue #1 da loja-mini até a main, com linha em `metricas/registro.tsv` |
| 6. Medir | Claude | RAM, disco e tempo de 2 tarefas em paralelo |

## Comandos

No desktop, na pasta com os arquivos de `servidor/`:

```bash
sudo ./preparar.sh --usuario <usuario>        # fase 0; --simular só mostra
./subir.sh                                     # fase 1; --status mostra estado, memória e disco
docker exec -i openbot bash -s < ferramentas.sh   # fase 2
docker exec -it openbot openbot login          # login (interativo)
```

## HD de 1 TB

O HD (`/dev/sdb`) **não está vazio**: é o disco antigo do Windows, com 802 GB de dados (arquivos,
backup de antes do Ubuntu, gravações, jogos). Ele **não** foi formatado. A cozinha roda no SSD
(`/srv/cozinha`, 83 GB livres no início). Depois que você salvar o que importa do HD, rode
`preparar.sh --disco /dev/sdb --formatar --apagar-dados-existentes` e mova os dados do Docker.

Essa descoberta virou trava no `preparar.sh`: `--formatar` recusa um disco que já tenha sistema de
arquivos, a menos que receba `--apagar-dados-existentes`.

## Decisões técnicas desta implantação

- **Versão fixada em 0.81.3** (`compose.yaml` e `subir.sh`). A 0.82.0 saiu no mesmo dia; o OpenBot
  não volta de versão depois de migrar o banco, então a atualização é decisão consciente, não
  automática.
- **Sem Tailscale SSH.** O SSH comum pela tailnet já funcionava; a política padrão do Tailscale SSH
  pede reautenticação no navegador e quebraria o acesso automático.
- **Rede bridge** no container (isolada). Se o app ficar lento pela tailnet (via TURN), medir antes
  de trocar para `network_mode: host`.
- **Limite de 12 GB** de memória no container.
- **`gh` sem chaveiro.** Num `docker exec`, o `gh` tenta o chaveiro do sistema pelo D-Bus e trava
  sem mostrar nada. O login usa `--insecure-storage` (token em `/data/.config/gh/hosts.yml`, modo
  600) e roda fora de terminal, mostrando o código no log:
  `docker exec -d -u openbot -e DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent openbot sh -c "gh auth login --insecure-storage -h github.com -p https -w > /tmp/gl.log 2>&1 </dev/null"`.

## O que o OpenBot já faz sozinho (a decidir)

- **Integração com Discord**, com menção ao agente: cobre o canal do grilling.
- **Rotinas com gatilho** de horário, webhook, menção ou **evento do GitHub**: uma rotina de 1 em 1
  hora substitui o cron do Linux (Q29); o gatilho do GitHub reage na hora.
- **API local de scripts** (`openbot-cli run "<agente>" "<tarefa>" --wait`).
