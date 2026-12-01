# Avaliação do pstack para a cozinha

Fonte: <https://github.com/cursor/plugins/tree/main/pstack> (licença MIT), lido em 2026-11-30.
O pstack é o conjunto de skills que poteto (Lauren Tan) usa no dia a dia na Cursor. Ele tem um
adaptador oficial para Claude Code (`docs/harness/claude-code.md`) e é instalado por plugin:

```
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

No Claude Code os comandos ganham prefixo (`/pstack:poteto-mode`). O que depende de recurso só do
Cursor (Automations/routines, Bugbot, cloud agents) é **pulado** com uma linha de aviso.

## Mapa: skill → estação da cozinha

### Adotar agora

| Skill | Estação | Por quê |
|---|---|---|
| `poteto-mode` + playbooks `bug-fix`, `feature`, `opening-a-pr`, `babysit` | Chef e Dev | Porta de entrada: escolhe o playbook, abre a lista de passos e chama as outras skills. |
| `create-verification-skill` | Verificação (alavanca) | Gera o `verify-<projeto>` com feature map, Launch/Drive/Evidence. É de onde veio a sua `verificar-entrega`. |
| `maintain-verification-skill` | Verificação | Mantém o feature map alinhado ao app (passe periódico, no máximo 1 PR). |
| `correct` | Self-improvement | Transforma erro repetido em arquitetura → tipo → lint → teste → doc, e mantém a **tabela regra → o que a garante**. |
| `reflect` | Self-improvement | Ao fim de uma tarefa longa, transforma o aprendizado em edição de skill. |
| `show-me-your-work` | Métricas / trilha | Log TSV append-only (decisão, por quê, evidência, resultado). É a matéria-prima das métricas. |
| `blast-radius` | Classificação de risco | Prova com código rodando o que a mudança pode quebrar fora do diff. |
| Princípios `prove-it-works`, `build-the-lever`, `encode-lessons-in-structure`, `guard-the-context-window`, `fix-root-causes` | Todos | O `poteto-mode` carrega quando o passo pede; são as suas anotações em forma de regra. |

### Adotar depois (quando houver volume ou confiança)

| Skill | Quando |
|---|---|
| playbook `autopilot-stack` | Primeiro autopilot: os agentes constroem e verificam PRs, **você** faz o merge. |
| playbook `autopilot-full` + `swarm` | Degrau seguinte: um dono por PR, um swarm verifica, o dono faz o merge. |
| `interrogate` | Revisão adversarial em PR de risco alto (o painel padrão mistura modelos; no Claude Code só Claude). |
| `eval` (playbook) | Medir se uma mudança de skill melhora o comportamento, com juiz cego. É o método para "com e sem fluxo". |
| `automate-me` | Gerar a **sua** `-mode` skill (a sua cozinha em forma de skill). Boa peça de portfólio. |
| Benny: `triage-issue-reports`, `reproduce-and-fix-issues` | Base para o agente de Triagem. Foi feito para Slack + Cursor Automations: precisa adaptar para GitHub Issues. |
| `how`, `why`, `recall`, `ketchup` | Conveniência do dia a dia. |

### Fora do escopo

`statechart`, `create/maintain-formal-verification-skill`, `ketchup-video`, `make-bot-ui` (Grok Bot),
playbooks `perf-issue`, `trace-forensics`, `runtime-forensics`, `visual-parity`, `hillclimb`, `arena`
(caro), `technical-writing` e `unslop` (feitos para inglês).

## Como o pstack mede confiança (Q17)

O pstack **não tem painel de métricas** de confiança. A confiança vem de **evidência por decisão**:

| Mecanismo | O que registra |
|---|---|
| `show-me-your-work` | Uma linha por decisão com ponteiro de evidência (SHA, PR, print). Auditado contra o transcript no fim. |
| `correct` | Tabela regra → o que a garante; cada check novo **tem de falhar num erro real do passado**. Regra repetida sem garantia = reincidência. |
| `autopilot-full` | Só bloqueia problema **reproduzido**; problema antigo vira follow-up; CI verde sozinho nunca autoriza merge. |
| `eval` | Experimento cego com juiz de outro modelo e rubrica escondida. |
| `explain-the-number`, `benchmark-checklist` | Antes de confiar num número, achar o que o limita. |

**Lacuna:** taxa de verificação correta, escapes, custo por PR e intervenções humanas (as suas
métricas da Q17) **não existem no pstack**. Elas seriam a contribuição própria desta cozinha,
calculadas a partir dos logs TSV + GitHub (PRs, reverts, issues reabertas).

## Sobreposições a resolver

| Tema | Já existe | pstack |
|---|---|---|
| Verificação | `verificar-entrega` (sua, derivada do pstack + bench) | `create-verification-skill` + regras do `autopilot-full` |
| Alinhamento de intenção | `grilling` / `grill-me` (Matt Pocock) | `in-your-own-words`, `sharpen`, `interrogate` |
| TDD, ensino, design | `tdd`, `teach`, `codebase-design` (Matt Pocock, já no Blotit) | `tdd`, `teach`, `architect` |
| Triagem | `triage`, `to-issues` (Matt Pocock, já no Blotit) | Benny `triage-issue-reports` |
