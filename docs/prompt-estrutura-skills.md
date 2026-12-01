# Prompt: estrutura de skills da cozinha e estudo do pstack

> Cole este arquivo como prompt numa sessão do Claude Code aberta nesta pasta
> (`kitchen`). Ele serve também como explicação para você ler.

---

## Contexto

Você está ajudando a montar a **cozinha**: o meu fluxo de desenvolvimento com agentes, agnóstico de
projeto, que eu uso em todos os meus projetos e exponho como portfólio. A analogia é a "cozinha
Michelin" da Lauren Tan (poteto): você investe no ambiente (ferramentas, skills, verificação) até que
a brigada de agentes entregue com qualidade sem eu estar lá, e eu provo por amostragem.

Leia antes de começar:

- `docs/notas-organizadas.md`: as ideias de base.
- `docs/decisoes.md`: tudo o que já foi decidido. **Não reabra essas decisões.**
- `docs/pstack-avaliacao.md`: o estudo das skills do pstack.

Peças já decididas:

- **Runtime:** OpenBot (usado como está) num desktop Ubuntu Server 24.04, ligado seg–sex das 09h às 22h,
  com 2 tarefas em paralelo. Tudo também precisa funcionar no Claude Code puro, sem o OpenBot.
- **Brigada:** Triagem (outer loop, GitHub Issues) · Chef (só planeja) · Dev (implementa e se verifica
  em risco normal) · Verificador independente (só em risco alto).
- **Skills base:** pstack + `verificar-entrega` como política de risco + do Matt Pocock só `grilling`,
  `to-issues`, `to-prd` e `domain-modeling`.
- **Projeto de teste:** Blotit (`adrianlnrc/Blotit`, privado, uso pessoal), com branch `staging`.

---

## Parte 1: como funciona a estrutura de skills em camadas

### Como o Claude Code acha uma skill

1. Ao iniciar a sessão, o Claude Code carrega **só o nome e a `description`** de cada skill disponível.
   O corpo do `SKILL.md` só entra no contexto quando a skill é acionada.
2. Ele aciona uma skill quando o pedido combina com a `description`, ou quando alguém a chama pelo nome
   (`/nome`).
3. As skills vêm de três lugares:

| Lugar | Caminho | Vale para |
|---|---|---|
| Pessoal (global) | `~/.claude/skills/<nome>/SKILL.md` | todos os projetos daquela máquina |
| Projeto | `<repo>/.claude/skills/<nome>/SKILL.md` | só aquele repositório |
| Plugin | instalado com `/plugin install` (ex.: `pstack@cursor-plugins`) | onde o plugin estiver ativo |

**Consequência:** cada skill global custa algumas linhas de contexto (a `description`) em **toda**
sessão, mesmo quando não é usada, e quanto mais skills parecidas, maior a chance de o agente acionar a
errada. Por isso nem tudo pode ser global.

### As três camadas

```
┌──────────────────────────────────────────────────────────────┐
│ 1. COZINHA (global, em toda sessão)                          │
│    pstack · grilling · to-issues · to-prd · domain-modeling  │
│    verificar-entrega · skills da própria cozinha             │
│    → como trabalhar: planejar, verificar, melhorar o ambiente│
├──────────────────────────────────────────────────────────────┤
│ 2. BIBLIOTECA DE DOMÍNIO (neste repo, ainda não instalada)   │
│    dominios/projeto-qlik-cloud · dominios/supabase · ...     │
│    → o que saber sobre uma área: Qlik, Supabase, LGPD...     │
├──────────────────────────────────────────────────────────────┤
│ 3. PROJETO (dentro de cada repositório)                      │
│    cozinha.yaml → declara quais domínios o projeto usa       │
│    .claude/skills/verify-<projeto> → a alavanca de verificação│
│    .claude/skills/<domínio> → cópias instaladas do manifesto │
└──────────────────────────────────────────────────────────────┘
```

- **Camada 1, cozinha:** fica versionada **neste** repositório e é instalada em `~/.claude/skills` no
  desktop Linux por um script (`cli/instalar-cozinha`). O pstack entra como plugin.
- **Camada 2, biblioteca de domínio:** também fica **neste** repositório, em `dominios/`, mas **não** é
  global. É um catálogo do qual cada projeto escolhe o que precisa.
- **Camada 3, projeto:** cada repositório tem um `cozinha.yaml`. Exemplo para o Blotit:

```yaml
projeto: blotit
dominios:
  - supabase
  - pwa-offline
verificacao: verify-blotit
branch_integracao: staging
risco_alto:
  - "apps/api/drizzle/**"   # migrations
  - "**/auth/**"
  - dados de saúde (LGPD)
```

Um script (`cli/sincronizar-dominios`) lê o manifesto e copia os domínios declarados para
`<repo>/.claude/skills/`. Assim o Dev, ao abrir o projeto, enxerga só as skills de domínio daquele
projeto, e a `description` delas aciona sozinha quando a tarefa pede.

### Como o Chef entrega o domínio ao Dev

1. O Chef lê o `cozinha.yaml` e a issue.
2. No brief para o Dev, ele cita **pelo nome** as skills de domínio que a tarefa exige
   ("use a skill `projeto-qlik-cloud` para a parte do ETL").
3. O Dev roda no repositório do projeto, onde essas skills já estão instaladas pela camada 3.
4. Se a tarefa toca uma área **sem** skill, o Chef registra a lacuna (Parte 3).

> A verificar na documentação do Claude Code: se a definição de subagente (`.claude/agents/*.md`)
> aceita pré-carregar skills pelo nome. Se aceitar, o Dev pode receber os domínios sem depender só
> da `description`.

---

## Parte 2: o estudo do pstack (resumo)

O detalhe está em `docs/pstack-avaliacao.md`. Em uma frase por grupo:

- **Adotar agora:** `poteto-mode` (playbooks `bug-fix`, `feature`, `opening-a-pr`, `babysit`),
  `create-verification-skill`, `maintain-verification-skill`, `correct`, `reflect`,
  `show-me-your-work`, `blast-radius` e os princípios (`prove-it-works`, `build-the-lever`,
  `encode-lessons-in-structure`, `guard-the-context-window`, `fix-root-causes`).
- **Depois:** `autopilot-stack` → `autopilot-full` + `swarm`, `interrogate`, playbook `eval`,
  `automate-me`, Benny (triagem e reprodução, a adaptar para GitHub Issues).
- **Fora:** verificação formal, statechart, perf/forensics, `make-bot-ui`, `arena`.
- **No Claude Code:** os comandos ganham o prefixo `/pstack:`, e o que só existe no Cursor
  (Automations, Bugbot, cloud agents) é pulado com uma linha de aviso. O gatilho do outer loop precisa
  ser nosso.
- **Métricas:** o pstack não mede confiança com números; ele exige **evidência por decisão** (log TSV,
  tabela regra → o que a garante, bloqueio só com falha reproduzida, `eval` com juiz cego). As métricas
  numéricas (taxa de verificação correta, escapes, custo por PR, intervenções humanas) são a
  contribuição desta cozinha, calculadas a partir desses logs e do GitHub.

---

## Parte 3: tarefa prática, criar uma skill de domínio pelo fluxo

Objetivo: eu **aprender** como uma skill de domínio nasce na cozinha, fazendo uma vez de ponta a ponta.

1. **Proposta.** Depois de uma tarefa real no Blotit, rode o `reflect` do pstack. Se aparecer
   conhecimento de domínio que se repete (por exemplo, regras do Supabase/RLS ou de sincronização
   offline), a proposta é uma skill nova.
2. **Issue.** O Chef abre uma issue neste repositório: `criar skill de domínio: <nome>`, com o motivo,
   as evidências (onde o agente errou ou demorou) e a `description` proposta.
3. **Aprovação.** Eu aprovo ou ajusto na issue. Nada é criado sem isso.
4. **Autoria.** O Dev escreve a skill em `dominios/<nome>/SKILL.md` seguindo o playbook
   `authoring-a-skill` do `poteto-mode`. O trabalho determinístico vai para um script dentro da skill;
   o `SKILL.md` fica enxuto.
5. **Eval.** Rode o playbook `eval` do pstack: a mesma tarefa com e sem a skill, juiz cego, rubrica
   escrita antes. Só promova a skill se ela ganhar.
6. **Instalação.** Adicione o domínio ao `cozinha.yaml` do Blotit e rode `cli/sincronizar-dominios`.
7. **Registro.** Uma linha no log `show-me-your-work` em cada passo, com evidência.

**Pronto quando:** existe uma skill em `dominios/`, com o resultado do eval registrado, instalada no
Blotit pelo manifesto, e eu consigo explicar com as minhas palavras por que ela é de domínio e não da
cozinha.

## Regras

- Escreva tudo em português.
- Não reabra decisões de `docs/decisoes.md`; se algo parecer errado, pergunte.
- Não coloque dados nem segredos do Blotit neste repositório (ele vai ser público).
- Faça só o que esta tarefa pede; o resto vai para o backlog em `docs/decisoes.md`.
