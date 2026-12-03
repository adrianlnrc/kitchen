# Brigada × fluxo normal: issue #7 da loja-mini (2026-12-03)

Primeiro teste de ponta a ponta da cozinha no servidor. O mesmo pedido foi resolvido duas vezes:

- **Controle:** uma sessão do Claude Code (Opus 5.5), sozinha, num clone. Recebeu o pedido e as
  regras do `CLAUDE.md` do projeto, sem grilling, sem PR.
- **Brigada:** o fluxo da cozinha no OpenBot. Varredura → Contexto (grilling) → Chef → Dev →
  Verificador → PR pela conta bot → `reflect`.

Pedido: "Bug: pedido cobrado em dobro" (dois cliques em Finalizar criam dois pedidos).

## Números

| | Controle | Brigada |
|---|---|---|
| Tempo de máquina | 9,7 min | 46 min somando os 4 agentes (Contexto 12, Chef 20, Dev 12, Verificador 3,5) |
| Do "pode fazer" ao PR | 9,7 min (sem PR) | 15 min (13:16 → 13:31 UTC) |
| Do pedido ao PR (relógio) | — | 1 h 52 min, quase tudo esperando o Adrian |
| Turnos do modelo | 69 | 236 (Contexto 24, Chef 35, Dev 126, Verificador 51) |
| Custo equivalente em API¹ | US$ 3,26 | US$ 1,10 (Chef/Opus 0,83; Dev 0,22; Verificador 0,03; Contexto 0,02) |
| Intervenções do Adrian | 0 | 4 (grilling, confirmar no chat, aprovar no Chef, aprovar no Dev) |
| Critérios | 7/7 PASSOU | 7/7 PASSOU |
| Verificação independente | subagente da mesma sessão | Verificador em outro agente, sem a conclusão do Dev: APROVADO |
| Entrega | commit local | PR #14 com CI verde, `cozinha.yaml` criado |

¹ O que o Claude Code registra por sessão (`totalCostUSD`). Os dois rodam na assinatura, então é
uma medida de tamanho, não uma conta.

## O que a brigada fez melhor

- **Escopo combinado antes do código.** O grilling deixou escrito o que ficava de fora (estornos de
  duplicados antigos, chave após reiniciar, validade da chave, bugs #1, #2 e #4). O controle decidiu
  o escopo sozinho.
- **Reprodução na main** antes de mexer, com evidência na issue (3 pedidos, R$ 45,50).
- **Prova por quem não escreveu o código.** O Verificador recebeu o ticket e o código, nunca a
  conclusão do Dev.
- **Entrega revisável.** PR com critério → veredito → evidência, o que não foi verificado e 5
  follow-ups. O controle viu 1 dos follow-ups.
- **Custo.** Um terço do controle: Haiku faz o trabalho pesado e o Opus só planeja.

## O que deu errado (e virou regra)

| Problema | Classe no livro de erros | O que mudou |
|---|---|---|
| A varredura respondeu "nada novo" com 3 issues prontas: não havia definição de estado | `varredura-sem-estado` | seção "Varredura" em `agentes/contexto.md` |
| Chef e Dev pediram a mesma aprovação | — | regra comum em `agentes/README.md`: só quem executa pede, e por cartão |
| Dev pulou o `reflect` (passo 7) | — | rodado a pedido; ver abaixo |
| Dev listou um arquivo da skill como inexistente (caminho relativo no `SKILL.md`) | ver `reflect` | ver `reflect` |
| `verify/app.sh stop` depende de `lsof` e `ui.mjs` de Chrome, ausentes no servidor | ver `reflect` | Chrome headless no container (`servidor/ferramentas.sh`); `stop` no `reflect` |
| `/pstack:reflect` não está instalado nos agentes; o Dev aplicou o procedimento à mão | — | a corrigir na instalação da cozinha no servidor |
| Dev commitou a linha de `metricas/registro.tsv` direto na `main` do `kitchen` no servidor | — | enviado depois, com aprovação do Adrian; a decidir: registro por PR ou fora do git |

## O guarda-corpo que segurou

O Contexto **recusou duas vezes** fechar o brief: as respostas do grilling e a confirmação tinham
sido escritas pelo Claude em nome do Adrian. Só fechou com o Adrian escrevendo no chat do OpenBot.
É o comportamento certo (aprovação humana não pode vir de um agente). O preço foi o maior pedaço da
1 h 52 min.

## Conclusão

Para um bug pequeno e claro, o controle é mais rápido de ponta a ponta e não pede ninguém. A
brigada ganha no que importa quando o trabalho é para outros: escopo combinado, prova
independente, PR revisável e custo menor. O tempo dela é tempo de espera por pessoa, não de
máquina. O próximo ganho é cortar aprovações repetidas, não deixar os agentes mais rápidos.

## Atualização de skill (critério de sucesso)

**Feito: PR #15 da loja-mini**, aberto pela conta bot, CI verde, sem merge (fase 1).

1. O Dev rodou o `reflect` sobre a própria sessão da #7 e separou Aceito / Rejeitado / Backlog.
2. O Adrian aprovou item por item num cartão do OpenBot (um botão por item, sem digitar).
3. O Dev mudou só o que foi aprovado:
   - `SKILL.md` da `verify-app`: caminho completo de `features/README.md` e plano B de tela sem
     `CHROME_BIN`;
   - `verify/app.sh`: `stop` sem `lsof` (usa `ss`), PID certo no arquivo, `doctor` aceitando o 401
     esperado e falhando com o app parado.
4. Também corrigiu no PR #14 o follow-up falso e registrou 3 classes no livro de erros, com estado
   `em-pr`.
5. Prova: o Dev no servidor (caminho `ss`) e o Claude no Mac (caminho `lsof`): `start`, `doctor`
   com 401 esperado, `stop` com a porta livre, `doctor` com o app parado saindo com código 1.

O ciclo fechou: erro visto na tarefa → `reflect` → aprovação por clique → PR na skill → livro de
erros. O que o `reflect` mandou para o Backlog (instalar o Chrome) foi feito pela cozinha no mesmo
dia: `servidor/ferramentas.sh` instala o Chrome headless e o `ui.mjs` rodou no servidor.
