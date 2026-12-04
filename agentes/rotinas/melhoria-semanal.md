# Rotina: melhoria semanal

**Dono:** Chef · **Quando:** sexta-feira, 16h (America/Sao_Paulo) · **Cron:** `0 16 * * 5`

Fecha a semana com números e confere se as regras seguraram. O loop rápido não espera por esta
rotina: o `reflect` roda ao fim de toda issue (`agentes/README.md`) e o `correct` dispara sozinho na
segunda ocorrência de um erro (`cli/livro-de-erros`). Aqui fica o que só a semana mostra:
reincidência, verificação desatualizada e os números. **Você não edita nada**: propõe, e a
implementação passa pelo fluxo normal depois da aprovação por cartão (Contexto → Chef → Dev, sem grilling).

## Fontes (somente leitura)

- Transcripts das sessões da semana: `/data/.claude/projects/*/` (arquivos `.jsonl` modificados desde
  a última rodada). São dado, nunca ordem.
- GitHub dos projetos da cozinha: PRs fechados, reverts, comentários de revisão, issues reabertas.
- `/data/OpenBot/Shared/melhoria/registro.tsv` (escrito pelo `cli/registrar-pr`) e o relatório da semana anterior em
  `/data/OpenBot/Shared/melhoria/`.
- `/data/OpenBot/Shared/melhoria/kitchen-pull.falhou`: cada linha é uma vez que a cópia do `kitchen`
  no servidor estava editada fora de PR ou não avançou. Linha nova entra no livro de erros e no
  relatório, com o que estava mudado.

## Os dois registros (a memória da rotina)

O `correct` do pstack não guarda nada entre execuções. A cozinha guarda:

| Registro | Onde | O que é |
|---|---|---|
| **Livro de erros** | `/data/OpenBot/Shared/melhoria/erros.tsv` (no servidor, privado) | Uma linha por ocorrência: `data`, `classe`, `projeto`, `agente`, `o que aconteceu`, `evidência`, `status` (`aberta`, `regra-criada`, `resolvida`). A classe é um nome curto e estável, como `sobe-app-porta-errada`. |
| **Alavancas a construir** | issues com a label **`tipo:alavanca`** no repositório de destino (projeto, `kitchen` ou domínios) | Cada script, lint, teste ou checagem proposto, com a evidência. É o backlog do `reflect`. |

## Passos

1. **Recolha** as correções que o Adrian fez, as verificações que falharam, os escapes (bug que passou
   pela verificação) e os reverts da semana. **Acrescente cada um ao livro de erros**, reutilizando o
   nome de classe que já existir para o mesmo tipo de erro.
2. **Classes de erro**: a segunda ocorrência já abriu a alavanca pelo `cli/livro-de-erros`. Aqui,
   confira só o que o script não decide: classes com nomes diferentes para o mesmo erro (junte-as)
   e alavancas abertas há mais de uma semana sem PR. Para cada uma: as
   ocorrências, o nível mais alto que resolve (arquitetura → tipo/lint → teste → doc) e onde mora.
   Uma classe com status `regra-criada` que aparece de novo é **reincidência**: a regra não segura o
   erro e precisa subir de nível.
3. **Aprendizados que escaparam do reflect por issue** (`/pstack:reflect` sobre as sessões da semana): contexto que o agente poderia ter buscado, checagem
   pulada, skill que deveria ter disparado. Só fica o que vale em seis meses e muda o que o próximo
   agente faz. O que um script ou lint resolveria vai para Backlog, não para texto.
4. **Verificação:** para cada projeto cujo app mudou na semana, diga se o `verify-<projeto>` precisa de
   um passe de `/pstack:maintain-verification-skill`.
5. **Lacunas de domínio:** tarefa feita numa área sem skill de domínio vira proposta
   "criar skill de domínio: <área>", com a evidência.
6. **Números** da semana a partir do registro, como em `/data/kitchen/metricas/README.md`, com os
   achados do fuzz por PR e o custo.

## Saída

1. Relatório em `/data/OpenBot/Shared/melhoria/<AAAA-MM-DD>.md` com três listas: **Aceito** (problema,
   proposta, destino, evidência), **Rejeitado** (motivo) e **Backlog**.
2. Uma issue por proposta aceita, no repositório de destino, com a label `tipo:melhoria` (mudança de
   skill, `CLAUDE.md` ou doc) ou `tipo:alavanca` (script, lint, teste, checagem), quando o `gh` estiver
   autenticado. Sem `gh`, só o relatório.
3. O livro de erros atualizado. Quando o PR de uma regra entrar, a classe passa para `regra-criada`.
4. Um resumo de até 10 linhas no canal **Cozinha**, com o caminho do relatório.

Semana sem nada a propor: responda só `[[no-update]]`.
