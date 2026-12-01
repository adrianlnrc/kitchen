# Arquitetura Agêntica — anotações organizadas

Fonte: anotações pessoais sobre o fluxo da Lauren Tan ("cozinha Michelin"), a serem aplicadas sobre o
[OpenBot](https://github.com/nightly-labs/openbot) (workspace desktop local-first com agentes persistentes:
Claude Code, Codex, Grok etc., cada um com workspace, fila FIFO, navegador embutido e mensagens entre agentes).

---

## 1. Tese central

- O modelo não é mais o gargalo. O gargalo é **expressar intenção e objetivo** de forma que o agente entenda.
- **Domain expertise** (entendimento do negócio) continua sendo seu. A pergunta é: *como eu levo isso pro meu agente?*
- **Comprimir intenção e significado nas palavras** — cada palavra do pedido carrega o máximo de sentido.
- **Verification + Environment = Confidence.** Você não escreve mais o código, mas pensa no que precisa ser feito,
  e **seu nome continua em cada entrega**.

## 2. A analogia: cozinha Michelin (escada de confiança)

| Cozinha | Agentes |
|---|---|
| Chef | Orquestrador que delega a execução |
| Facas, garfos, estações | Skills, CLIs, scripts, ferramentas personalizadas |
| Brigada que trabalha sem o dono | Agentes que reúnem contexto, implementam, verificam e mergeiam |
| Dono prova a comida de vez em quando | Você amostra PRs / testa o produto |

- Gaste tempo **construindo o restaurante**, não cozinhando: uma cozinha que funcione sem você lá.
- **Escada de confiança**: a autonomia aumenta conforme a verificação prova que pode aumentar.
- Ambiente bom = gente nova (humano ou agente) produtiva e com qualidade **desde o dia 1**.

## 3. Alinhamento de intenção — Grilling

- Skill em que o agente interroga o usuário até alinhar **intenção** e **objetivo** antes de executar.
- É a porta de entrada de qualquer trabalho na cozinha.

## 4. Verificação (a skill nº 1)

- Dar ao agente **mãos e olhos**: rodar o código, usar o produto como um humano usaria.
- Debugar, rastrear erros, tirar **snapshots/prints**, ver o resultado e **iterar em loop** até ficar bom.
- Ferramentas: Playwright, Chrome DevTools Protocol, chamadas de API.
- Objetivo: gerar **confiança (trust)** no trabalho do agente.

## 5. Determinístico vs. julgamento (gestão da janela de contexto)

- **Extraia a parte determinística para código** (script / CLI dentro da skill); deixe ao modelo só o que exige **julgamento**.
- A skill fica **enxuta**: instruções leves sobre *como usar* a CLI; o trabalho mecânico vai pra CLI.
- Isso comprime informação, economiza contexto e dá **consistência**.
- Regra prática: **algo que o agente sempre erra → vira script/CLI.**
- Pergunta em aberto: *o quanto skills e regras podem ser determinísticas?*

## 6. Observação → ferramenta ("lint rule")

- Toda falha do agente (ou algo que podia ser melhor) é um sinal: dê um passo atrás e pergunte
  *como transformo isso numa lint rule / ferramenta do ambiente?*
- Benefício: o agente não fica sobrecarregado de regras para lembrar — **o ambiente lembra por ele**.
- Uma boa codebase **muda fácil sem afetar o sistema inteiro**.

## 7. Volume

- Pré-requisito para escalar PRs/entregas é o **ambiente**.
- Tempo investido em ferramentas da cozinha > tempo gasto cozinhando.

## 8. Inner loop e Outer loop

- **Inner loop**: projetos no Claude Code / Cursor, com um **orquestrador (chef)** que delega a execução.
- **Outer loop**: um bot (ex.: Grok bot no Slack via MCP) que **reúne contexto externo** e envia para o inner loop por mensagem.
- Você não abre o projeto: só diz ao bot "crie um projeto X para esta série de tarefas".

## 9. Gatilho automático da cozinha (Routines)

- Agentes buscam contexto sozinhos nos canais de comunicação (Slack, Linear, tickets).
- Exemplo de rotina: *assine este canal; ao ouvir um bug report → triagem → verifique se existe na main →
  reproduza → corrija usando a skill de verificação e as demais.*
- Respostas **baseadas em dados e verificação via skills**, não em inferência/alucinação.
- **Não é** "1 ticket = 1 agente". É um **buffer**:
  1. resolver o issue,
  2. registrar (append) num documento,
  3. revisar o contexto dos tickets e **detectar padrões** (vários bugs = mesma causa) para não duplicar trabalho.
- Agentes de contexto: um monitora intenção/objetivo nos canais; outro junta bug reports, pedidos de feature e
  limitações de infraestrutura.

## 10. Autopilot (pstack)

- Meta: você só revisa PRs já implementados.
- Cada PR dispara verificação com **quality gates e guardrails**, e **fuzz**: rodar o app, clicar como humano,
  procurar regressões e bugs, corrigir sozinho até o PR passar.
- Custo alto de tokens → **otimizar**: 1 verificador em vez de 10? Auto-verificação? Decidir **com métricas**.

## 11. Onde o OpenBot entra (hipótese a validar)

| Conceito | Recurso do OpenBot |
|---|---|
| Agentes persistentes da brigada | Agentes persistentes com workspace próprio |
| Buffer / fila de trabalho | Filas FIFO com pausa, retomada, persistência |
| Chef delegando | Canais compartilhados com dono da tarefa e delegação explícita |
| Mãos e olhos (verificação) | Navegador embutido controlável + Computer Use |
| Cozinha 24h | Servidor headless (VPS/Docker) |
| Outer loop | Agente que conversa com o canal externo e envia mensagens a outros agentes |

---

## Perguntas em aberto (para o grilling)

- Qual é o produto/codebase que a cozinha vai cozinhar?
- O OpenBot é a base a ser usada como está, forkada, ou estendida por plugins?
- Qual canal é o outer loop (Slack, Linear, WhatsApp, GitHub Issues)?
- Qual o primeiro degrau da escada de confiança — o que o agente pode mergear sozinho?
- Como medir confiança e custo de verificação?
