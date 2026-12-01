# Prompt: levantar tudo sobre o acesso ao desktop Linux

> Cole este prompt numa **nova sessão** do Claude Code no Mac. Ele só levanta informação: não muda
> nada no Mac, no desktop nem na tailnet. O resultado volta para o projeto `kitchen`.

---

## Objetivo

Quero montar no meu desktop Linux a "cozinha" de agentes do projeto
`~/Documents/Central/Claude/Projects/kitchen` (leia `docs/decisoes.md` lá para o
contexto). Antes disso, preciso de um retrato fiel de **como eu acesso esse desktop hoje** e do que já
está configurado nele, inclusive o que ficou de um projeto anterior que usava o nó `bots` da minha
tailnet.

Fatos que eu já sei:

- Desktop: Ryzen 5 3600, 16 GB RAM, SSD 120 GB, HD 1 TB (não usado), RTX 2060, **Ubuntu Server 24.04**
  sem interface gráfica. Liga seg–sex, 09h–22h.
- A minha tailnet tem três nós: o iPhone, o MacBook e um nó chamado `bots`. Os IPs e o nome da
  tailnet saem do `tailscale status`. O `bots` é de **outro projeto** que eu estava testando; não sei
  se é o desktop ou outra máquina.

## O que levantar

### 1. No Mac (somente leitura)

- Projetos antigos que mencionem o desktop, o nó `bots`, Tailscale, SSH, VPS ou "servidor": procure em
  `~/Documents` (comece pelas pastas recentes em `~/Documents/Central`) e liste os arquivos relevantes
  com uma linha sobre cada um.
- `~/.ssh/config` e `~/.ssh/known_hosts`: quais hosts apontam para o desktop ou para IPs `100.x`.
  Liste nomes de host, usuários e **nomes** de arquivos de chave. **Nunca mostre o conteúdo de chaves
  privadas.**
- `tailscale status` e `tailscale status --json` (se a CLI existir): qual nó é qual, sistema
  operacional de cada um, se o Tailscale SSH está ativo, tags e se o nó é efêmero.
- Sessões anteriores do Claude Code sobre esse projeto antigo (`~/.claude/projects/`): só os títulos e
  o resumo do que foi feito no servidor.

### 2. No desktop (somente leitura, só se o acesso já funcionar)

Se conseguir entrar por `ssh` ou `tailscale ssh` **sem eu digitar senha**, rode apenas comandos de
leitura:

- `hostnamectl`, `lsb_release -a`, `uname -a`, `whoami`, `id`
- `free -h`, `nproc`, `lsblk -f`, `df -h` (confirmar SSD e HD, e se o HD está montado)
- `tailscale status`, `tailscale debug prefs | grep -i ssh` (Tailscale SSH ativo?)
- `systemctl list-units --type=service --state=running` (o que roda hoje)
- `docker --version`, `docker ps -a`, `docker info | grep -i "root dir"` (se existir)
- `node --version`, `git --version`, `gh auth status`, `claude --version` (se existirem)
- `crontab -l` e `ls /etc/cron.d`
- O que sobrou do projeto `bots`: diretórios, containers e serviços com esse nome

Se pedir senha, **pare** e me diga o comando exato para eu rodar.

## Entrega

Escreva um relatório em
`~/Documents/Central/Claude/Projects/kitchen/docs/acesso-desktop.md` com:

1. **Como entro hoje:** caminho Mac → desktop (Tailscale SSH, SSH com chave, nome do host, usuário).
2. **O nó `bots`:** o que é, a qual projeto pertence e se deve ser mantido, renomeado ou removido
   (recomende; não altere).
3. **Estado do desktop:** sistema, discos, serviços, o que já está instalado.
4. **Restos do projeto antigo** que conflitam com a cozinha (portas, containers, crons, credenciais).
5. **Lacunas:** o que falta para a cozinha (ex.: Tailscale SSH desligado, HD não montado).
6. **Comandos que eu preciso rodar** (os que exigem senha ou mudam algo), cada um em seu bloco.

## Regras

- Somente leitura. Nenhuma instalação, remoção, mudança de configuração ou de ACL na tailnet.
- Nunca copie chave privada, token ou senha para o relatório nem para a conversa: cite só o
  caminho do arquivo. No relatório, chame os nós pelo papel (iPhone, Mac, desktop) e não escreva
  IPs nem o nome da tailnet: o repositório vai ser público.
- Escreva em português.
