# O fluxo da Lauren Tan na cozinha

A ideia em uma frase: **o modelo já não é o problema; o problema é dar a ele intenção clara, um
ambiente bom e um jeito de provar o trabalho.** Verificação + ambiente = confiança.

Cada linha: a ideia, por que ela importa, como está aqui e se já existe.

| Ideia | Por quê | Como está na cozinha | |
|---|---|---|---|
| **Intenção antes de tudo** | O agente faz o que entendeu, não o que você quis | A Iris faz o grilling em feature e projeto novo; bug vai da reprodução direto ao brief | ✅ |
| **Ambiente produtivo no dia 1** | Gente nova (e bot novo) entrega sem perguntar onde fica cada coisa | Repositório kitchen, `cozinha.yaml` em cada projeto, [Comece aqui](../comece-aqui.md) e `cli/conferir-ambiente` | ✅ |
| **Escada de confiança** | Você não escreve o código, mas seu nome vai em cada entrega | A `main` só aceita com a sua review; métricas decidem quando dar mais autonomia | ✅ |
| **Verificação: mãos e olhos** | Sem rodar o app, o agente adivinha | `verificar-entrega` (como provar) + `verify-<projeto>` (o roteiro do app, com Chrome e API) | ✅ |
| **Fix + fuzz** | Os critérios provam o pedido; o fuzz acha o que ninguém pediu e quebrou | Em todo PR que toca tela ou API: 10 min usando o app como usuário, corrige o que achar | ✅ |
| **Determinístico em script** | Script não esquece e não gasta contexto; o modelo fica com o julgamento | Risco e fuzz (`classificar-risco`), formato do PR (`checar-pr`), registro de PRs, livro de erros, prévia, domínios | ✅ |
| **Falha vira ferramenta** | Regra em texto o agente esquece; ferramenta ele não pode pular | Livro de erros: na 2ª vez o script abre a alavanca (`correct`) | ✅ |
| **O método no contexto** | O poteto-mode é a base; em texto solto o bot ignorou (issue #7) | O `CLAUDE.md` importa o poteto-mode no Fábio e no Jax e os princípios na Iris e no Bigode; o check do PR prova que foi seguido | ✅ |
| **Loop curto de melhoria** | Esperar a sexta deixa o próximo bot bater no mesmo erro | `reflect` ao fim de toda issue; o semanal só fecha números e reincidência | ✅ |
| **Volume vem do ambiente** | Mais PRs sem ambiente é mais retrabalho | Tempo gasto em ferramentas da cozinha, não em código de projeto | ✅ |
| **Buffer de padrões** | Dez tickets podem ser uma causa só | A Iris junta issues de mesma causa antes de abrir trabalho | ✅ |
| **Inner e outer loop** | Quem orquestra não deveria caçar contexto | Dentro: o Fábio planeja e delega. Fora: a Iris traz o contexto | ✅ |
| **Gatilho automático** | Bots pegam contexto sozinhos nos canais | A Iris varre o GitHub de hora em hora e cruza o canal Melhorias; escutar Discord ou Slack **ainda não existe** | ⚠️ |
| **Relatos dos usuários** | Bug e ideia chegam por vários canais | Canais de entrada numa tabela do time de startup; o Atendimento faz a triagem. E-mail e formulário **ainda não existem** | ⚠️ |
| **Dormir e confiar** | Os bots entregam enquanto você dorme, e você prova uma amostra | O Jax dá merge na `dev`; a `main` espera o seu teste da prévia | ✅ |

## O que é script e o que é agente

| Script (sempre igual) | Agente (julgamento) |
|---|---|
| Regras chegam ao servidor, CLAUDE.md e skills de cada bot | O que o pedido quer dizer (Iris) |
| Projeto novo, labels, domínios, prévia | O plano e as skills a usar (Fábio) |
| Piso do risco e se precisa de fuzz | Subir o risco por um motivo que o script não vê |
| Formato do PR, princípios citados, label de risco | O código e a prova (Jax) |
| Registro de PRs, contagem do livro de erros | Se a prova se sustenta (Bigode); o que aprender (reflect) |
