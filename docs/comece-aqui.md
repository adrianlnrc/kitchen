# Comece aqui

O que você precisa ter para a cozinha funcionar. Rode `cli/conferir-ambiente` no Mac: ele confere
cada item abaixo e diz o que falta.

```bash
COZINHA_SERVIDOR=<usuário@host> cli/conferir-ambiente
```

## As cinco perguntas

| Pergunta | Resposta |
|---|---|
| **Onde eu trabalho?** | No GitHub (issues e PRs) e no app do OpenBot (canais e cartões de aprovação). Código você não escreve. |
| **Qual é o meu ambiente?** | Um servidor na tailnet com o OpenBot em Docker. O kitchen fica em `/data/kitchen` e se atualiza sozinho a cada 5 min. |
| **Quais bots eu tenho?** | A brigada (Iris, Fábio, Jax, Bigode), que constrói. Os times à parte, que não mexem em código: startup e estúdio, que recomendam e produzem; e a loja (Vitrine, no repositório privado `kitchen-loja`), que altera anúncios com cartão e posta no TikTok o vídeo aprovado na Mesa. |
| **Quais são os canais?** | Issues do GitHub (bugs e pedidos, o buffer), canal Cozinha (a brigada), canal Startup (decisões), canal Melhorias (features e backlog) e caixa de entrada do Atendimento (relatos dos usuários). |
| **O que eu decido?** | Cartões no app, a review que libera a `main` e o teste da prévia. O resto anda sozinho. |

## O que configurar, em ordem

| # | O quê | Por quê | Como |
|---|---|---|---|
| 1 | Servidor na tailnet, com ssh do Mac | Os bots rodam lá, ligados mesmo com o Mac fechado | `servidor/preparar.sh` e `servidor/subir.sh` |
| 2 | Conta bot no GitHub | O servidor abre PR e comenta como colaborador, nunca como você | Convide a conta com escrita em cada projeto |
| 3 | Importar a brigada no OpenBot | Cria os 4 bots com papel, rotina e canal | `cli/gerar-importacao`, depois Server settings → Import |
| 4 | Ligar Local scripts de cada bot | Sem isso o CLI não enxerga o bot | No app, em cada agente |
| 5 | Timers do servidor | Regras e Drive chegam sozinhos | `atualizar-kitchen.sh --instalar` e `drive.sh --instalar` |
| 6 | Topic `cozinha` no repositório | É como um projeto entra; a Iris faz o resto (`cli/iniciar-projeto`) | No GitHub, em Topics |
| 7 | Acesso aos MCPs, por agente | Cada bot vê só a ferramenta de que precisa (ex.: Vercel só Iris e Fábio) | No app, em Servidores MCP |

## Ainda não existe

- **Escutar canais de mensagem** (Discord, Slack): a Iris só varre as issues do GitHub, de hora em hora
  nos dias úteis.
- **E-mail, formulário ou WhatsApp** como canal de entrada: a tabela "Canais de entrada" do time de
  startup ganha uma linha quando entrar.
- **Check obrigatório** em repositório privado no plano Free: o GitHub não trava a `dev`; o Dev não dá
  merge com o check vermelho, e a rotina semanal acusa se der.

## Para entender o porquê

- [O fluxo da Lauren Tan na cozinha](estudo/agent-workflow.md): cada ideia, como ela está aqui.
- [Decisões](decisoes.md) e [perguntas e respostas](estudo/perguntas-e-respostas.md).
