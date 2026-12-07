# Decisões (grilling)

## Rodada 1 — 2026-11-30

| # | Decisão |
|---|---|
| Q1 | O projeto é **o meu fluxo de desenvolvimento com agentes**, usado como **portfólio** de como trabalho no dia a dia. |
| Q2 | OpenBot **usado como está** (runtime); skills, CLIs, rotinas e agentes ficam neste repositório. |
| Q3 | Uso **pessoal agora, comercial depois** (atenção: OpenBot é PolyForm Noncommercial). |
| Q4 | O ambiente deve servir a **outras pessoas** (produtivas desde o dia 1). |
| Q5 | Outer loop: **GitHub Issues** primeiro; avaliar Linear. |
| Q6 | Esta pasta = **docs + executável** (`docs/`, `skills/`, `cli/`, `agents/`). |
| Q7 | **Só Claude Code** por enquanto (única assinatura); outros provedores depois, para teste. |

## Rodada 2 — 2026-11-30

| # | Decisão |
|---|---|
| Q8 | Projeto de teste: **Blotit** (`adrianlnrc/Blotit`). Comparar desenvolvimento **com e sem** o fluxo, o self-improvement do ambiente e a verificação dos agentes. Reaproveitar `workflow/skill-verificar-entrega 2`. |
| Q9 | Tudo em **português** inicialmente. |
| Q10 | Provas de portfólio (log falha → ferramenta, métricas, GIFs, issues públicas): **backlog**. |
| Q11 | Skills e CLIs funcionam **também no Claude Code puro**, sem o OpenBot. |
| Q12 | Começa no **Mac**, vai para servidor depois. RAM do Mac a avaliar (16 GB, ~13,5 GB em uso, swap 2,4 GB). |
| Q13 | Brigada: **Triagem** (outer loop) · **Chef** (só planeja) · **Dev** (implementa e se verifica em risco normal) · **Verificador independente** (risco alto). |
| Q14 | Degrau **(b)**: merge sozinho de PRs pequenos que passaram na verificação, **com métricas** de verificação, erros, lint rules e evolução, para que a confiança seja baseada em resultados. |

## Rodada 3 — 2026-11-30

| # | Decisão |
|---|---|
| — | Base de skills: **pstack** (`cursor/plugins/pstack`), já validado em uso real. Avaliação em [pstack-avaliacao.md](pstack-avaliacao.md). |
| Q15 | Branch **`staging`**: PRs de impacto significativo vão para lá; você promove para a main. Blotit é uso pessoal. |
| Q16 | Os agentes rodam no **desktop Linux** (não no Mac). |
| Q17 | Métricas aprovadas; comparar com o que o pstack faz (ver avaliação). |
| Q18 | A cozinha é **agnóstica de projeto**, para todos os projetos. A expertise de domínio entra como **skills acionadas sob demanda** (ex.: `projeto-qlik-cloud`) que o Dev carrega, em vez de criar mais agentes. |
| Q19 | Login de teste: **modo local com usuário de seed**. |
| Q20 | Blotit continua **privado**; portfólio sem dados dele. |

## Rodada 4 — 2026-11-30

| # | Decisão |
|---|---|
| Q21 | **pstack como base** + `verificar-entrega` como **política de risco** (quem prova e quando chamar o verificador independente). |
| Q22 | **pstack é a base**; do Matt Pocock ficam só `grilling`, `to-issues`, `to-prd`, `domain-modeling`. |
| Q23 | Desktop Linux = **máquina dedicada à cozinha**, comandada pelo app OpenBot (Mac e iPhone). Liga **seg–sex, 09h–22h**. Ryzen 5 3600 (6c/12t), 16 GB RAM, SSD 120 GB, HD 1 TB livre, RTX 2060 (não usada). **Ubuntu Server 24.04**, sem interface gráfica. **2 tarefas em paralelo** no início, aumentar só depois de medir memória, disco e tempo. Nativo × Docker: **comparar isolamento antes de decidir**. |
| Q24 | Skills em **camadas**: cozinha global + domínio por projeto, declarado num manifesto. Explicação e prompt em [prompt-estrutura-skills.md](prompt-estrutura-skills.md). |
| Q25 | Criação de skill de domínio: `reflect` propõe → Chef abre issue → você aprova → `eval`. **Testar na prática** para aprender. |
| Q26 | **Tailscale** já configurado (nós: iPhone, MacBook e `bots`). Gatilho a definir na rodada 5. |

## Rodada 5 — 2026-12-01

| # | Decisão |
|---|---|
| Q27 | **Docker**, com o diretório de dados do Docker e os volumes no **HD de 1 TB**; teste curto (RAM, disco, tempo) antes de fechar. |
| Q28 | O nó `bots` da tailnet é de **outro projeto**. O acesso ao desktop vai ser levantado por outra sessão: [prompt-acesso-desktop.md](prompt-acesso-desktop.md). |
| Q29 | Gatilho: **cron no Linux de 1 em 1 hora** durante o expediente + varredura ao ligar. Action via tailnet no backlog. |
| Q30 | Toda issue passa pela **Triagem**, que classifica e comenta; a implementação só começa com a label **`cozinha`**. |
| Q31 | Ordem: **estruturar este repositório → alavanca do Blotit (no Mac) → servidor**. Desenho: [cozinha-estrutura.excalidraw](cozinha-estrutura.excalidraw). |
| Q32 | Mais uma rodada curta só para **credenciais**; métricas e backup decididos na implementação. |

## Rodada 6 — 2026-12-01

| # | Decisão |
|---|---|
| Q33 | **Conta bot** separada no GitHub, colaboradora só nos repositórios da cozinha, com token fine-grained com validade. |
| Q34 | Os bots **entregam PRs na main** depois da verificação; você fica com a **amostragem**. (Substitui a branch `staging` da Q15.) |
| Q35 | `claude login` uma vez no container, credencial num volume no HD, fora do repositório. |
| Q36 | Repositório de teste passa a ser **`adrianlnrc/loja-mini-teste-lote2`** (privado): o app de brinquedo do bench, que já tem `verify-app`, `semaforo.json`, registro de merges e 8 issues. |
| — | **Outer loop é um agente, não um gatilho.** O Agente de contexto lê os canais (GitHub Issues hoje; Linear, WhatsApp e e-mail depois), reúne contexto, reproduz, junta padrões no buffer, faz o **grilling com você** (intenção + condição de pronto) e só então entrega o brief ao Chef. O grilling substitui a label `cozinha` da Q30 como portão de entrada. |
| — | Skill **`desenho`** criada em `skills/desenho` (gerador determinístico + prévia) e ligada em `~/.claude/skills/desenho`. |

## Rodada 7 — 2026-12-01

| # | Decisão |
|---|---|
| — | **Grilling acontece nos canais**: Discord (canais com o time; o bot manda mensagens e pode ser marcado com @) e no chat do OpenBot. |
| — | **Blotit fica** como segundo projeto, depois da loja-mini. |
| — | O repositório da cozinha passa a se chamar **`kitchen`**. |
| — | Skill `desenho`: regra de folga (rótulo a ≥ 12 px de caixa e de seta), texto solto com sobra de largura, exportação PNG/SVG para README. |

## Rodada 8 — 2026-12-02

Depois de ler o handoff da sessão paralela sobre o OpenBot (documento privado, fora deste repositório).

| # | Decisão |
|---|---|
| — | **Conta oficial do OpenBot** (openbot.run) para login e sinalização. Mantém Discord e gatilho do GitHub, que ficam desligados no serviço auto-hospedado. Sem Cloudflare, domínio, VPS ou SMTP. |
| — | Correção da Q28: o desktop da cozinha **é** o nó `bots` da tailnet (onde roda o Rakazo, a remover). Docker e Tailscale já estão instalados nele. |
| — | A varredura de 1 em 1 hora (Q29) vira uma **rotina do OpenBot** no agente Contexto (cron `5 9-21 * * 1-5`), não um cron do Linux. Fica desligada até existir a conta bot do GitHub. |
| — | Modelos: **Chef em Opus**; Contexto, Dev e Verificador seguem no Haiku 5.5 (padrão do OpenBot) até as métricas pedirem outra coisa. |
| — | **Melhoria semanal**: rotina do Chef, sexta 16h, que roda `correct`, `reflect` e `maintain-verification-skill` sobre a semana e propõe melhorias como issues (label `melhoria`). Nada é editado pela rotina. Procedimento em `agentes/rotinas/melhoria-semanal.md`. |
| — | A brigada entra no OpenBot por **importação** (`cli/gerar-importacao`). As instruções de cada agente apontam para `/data/kitchen/agentes/`: o repositório é a única fonte. |

## Rodada 9 — 2026-12-03

| # | Decisão |
|---|---|
| — | Um projeto pode declarar **vários domínios**, e um domínio pode ter **várias skills**. |
| — | Primeiros domínios: **`qlik`** (`projeto-qlik-cloud` + `governanca-linhagem`) e **`tarea`** (`image-slide-generator`). A Tarea é a casa que entrega para vários clientes, então é domínio; o cliente continua sendo projeto. |
| — | Domínios com padrão de trabalho próprio ficam num repositório **privado `kitchen-dominios`**, clonado ao lado do `kitchen`. O `sincronizar-dominios` lê as duas fontes. Sem dado de cliente em nenhuma das duas. |
| — | Slides são feitos pelo Dev com a skill do domínio `tarea`, sem bot designer (o designer no Gemini fica no Backlog). |
| — | O Qlik é o primeiro domínio testado. |
| — | O servidor acessa o GitHub pela **conta bot** (Q33), que também abre os PRs. A conta bot é a **segunda conta do Adrian**, colaboradora com escrita só nos repositórios da cozinha. Uma deploy key não serve: ela só faz `git push`, não abre PR. O login é feito com `gh auth login` pelo navegador, entrando como a conta bot. Correção da Q33: um token fine-grained de outra conta não acessa repositórios pessoais do Adrian. |
| — | **Fase 1:** o Adrian aprova cada PR e os agentes nunca dão merge. **Fase 2:** merge automático por tipo de mudança, quando a escada de `metricas/README.md` for atingida. |

## Rodada 10 — 2026-12-03 (depois do primeiro teste de ponta a ponta)

| # | Decisão |
|---|---|
| — | Correção da Q22: das skills do Matt Pocock, os agentes ficam **só com o `grilling`, e só no Contexto**, para alinhar a intenção quando um pedido for ambíguo. O plugin fica desligado nos outros papéis. |
| — | Skill só muda **por PR**; nenhum agente cria skill local no OpenBot. |
| — | A `main` do `kitchen` **só aceita PR** (ruleset com 1 aprovação; o Adrian passa por cima). O registro de métricas também vai por PR. |
| — | O servidor atualiza `kitchen` e `kitchen-dominios` sozinho, a cada 5 min (`servidor/atualizar-kitchen.sh`). |
| — | Projeto da cozinha é o repositório com o topic **`cozinha`** no GitHub; o Adrian cria o repositório, convida a conta bot e põe o topic. |
| — | Correção da Q34: **git flow padrão** em todo projeto. O Dev abre o PR para a **`dev`** e **ele mesmo dá o merge** com CI e prova verdes (em risco alto, depois do APROVADO do Verificador); o **Chef leva ao Adrian o roteiro de teste** (como abrir a `dev` rodando, o que conferir); o Adrian testa; o Chef abre o PR de promoção `dev` → `main` e só dá o merge na **`main` com review APPROVED da conta do Adrian** (feita por ele no GitHub ou pelo Claude Code a pedido dele). A issue fecha na promoção (`Closes #N`). Desenho: [git-flow.png](git-flow.png). |
| — | **Prévia da `dev` para o Adrian, em qualquer projeto:** o Chef sobe o app no servidor e abre `cli/previa`, um encaminhador numa vaga de 8800 a 8809; o `tailscale serve` leva a vaga à tailnet em HTTPS, e o Adrian abre o link no Mac ou no iPhone. Nada fica público. Prints desktop e celular com `cli/print-tela`. A hospedagem de sites do OpenBot não serve: só estática e pública. |
| — | Repositório privado no plano Free não tem ruleset: lá, a regra da `main` é garantida só pelas instruções e pela melhoria semanal. GitHub Pro resolve. |
| — | **Labels padrão** `grupo:valor` em português, uma cor por grupo (`tipo`, `estado`, `risco`, `origem`), em `modelos/labels.json`, aplicadas por `cli/padronizar-labels`. |
| — | **Grilling só em feature nova ou projeto novo.** Bug vai da reprodução direto para o brief: o "pronto quando" é o cenário do relato acontecendo como esperado, mais um teste. Escolha que o relato não responde fica com a opção mais conservadora, escrita no brief em `Decidido pelo Contexto`; o Adrian vê no roteiro de teste. Melhoria e alavanca também não têm grilling, porque já chegam aprovadas por cartão. |
| — | **Projeto novo entra sozinho.** O Adrian só cria o repositório, convida a conta bot e põe o topic `cozinha`. A varredura do Contexto (de hora em hora) acha o repositório sem `cozinha.yaml` e roda `cli/iniciar-projeto`, que cria a `dev`, aplica as labels e abre a issue de início. Essa issue passa pelo grilling (domínios, prévia sem segredos, risco) e vira o primeiro PR do Dev, com o `cozinha.yaml` e a `verify-<projeto>`, pela `dev` e pela promoção. A rotina de varredura só aponta para a seção "Varredura" do `contexto.md`, sem projeto fixo. |

## Rodada 11 — 2026-12-03 (time de startup)

| # | Decisão |
|---|---|
| — | **Time de startup à parte da brigada:** Growth, Produto (lidera o canal), Atendimento, Jurídico e Financeiro, em `times/startup/`. Não mexe em código nem em repositório de projeto, e não muda a regra de que expertise de código entra por skill de domínio. Testa três formas: pedido no canal com consolidação, rotina de cada um e atendimento com escalonamento. Empresa do teste: a fictícia Comandinha. Os bots recomendam; o Adrian decide e executa. |
| — | Time novo nasce de `times/<time>/time.json` com `cli/gerar-importacao-time`; as instruções ficam no repositório e chegam pelo pull automático. |
| — | **Descrição de agente e instruções de canal só apontam para os arquivos.** Nada de resumo do papel no OpenBot: o texto diz quem o agente é, que a fonte da verdade são `agentes/` (ou `times/<time>/`) e que eles mudam por PR. Mudar uma regra é mudar o arquivo; o OpenBot não precisa ser editado de novo. Vale para a brigada e para os times (`cli/gerar-importacao`, `cli/gerar-importacao-time`). |

## Rodada 12 — 2026-12-03 (startup constrói o produto pela cozinha)

| # | Decisão |
|---|---|
| — | **Domínios públicos `marketing` e `vendas`**, a pedido do Adrian, a partir de uma aula de funil de vendas ([estudo](estudo/funil-de-vendas.md)). Os bots do time de startup leem o `SKILL.md` direto em `/data/kitchen/dominios/`, sem skill local no OpenBot. O `eval` ainda vai ser feito. |
| — | **Skills adaptadas de `coreyhaines31/marketingskills` (MIT)**, só as que servem ao fluxo da startup (decidir produto pelo funil): `contexto-de-produto`, `pesquisa-de-cliente`, `benchmark-de-concorrentes`, `testes-ab`, `criativos-de-anuncio`, `conversao-de-pagina`, `onboarding-e-ativacao`, `prevencao-de-churn`, `precificacao`. Traduzidas e enxutas, com a regra do time (o bot recomenda, o Adrian executa); cada pasta leva a licença original. As de execução de canal (SEO técnico, ASO, pop-ups, imprensa, eventos, influenciador…) ficam de fora até haver uso. |
| — | **Contexto de produto por empresa** (`times/startup/empresa/contexto-de-produto.md`): ICP, personas, concorrentes, objeções, linguagem do cliente. Aprendizados aprovados em cartão vão para `/data/OpenBot/Shared/startup/aprendizados.md`. |
| — | **A startup usa a cozinha para construir o produto.** Complementa a Rodada 11: o time continua à parte e sem mexer em código, mas ganha uma ponte. |
| — | **Chefe da startup** (`times/startup/chefe.md`): recebe as ideias de feature do Adrian e lidera o canal **Melhorias** (Chefe, Growth, Produto, Atendimento, Financeiro e, quando precisar, Jurídico). O canal Startup continua com o Produto. |
| — | **O grilling do Chefe é guiado pelo Growth:** cada pergunta parte do que as campanhas e o funil mostram (promessa do criativo vencedor, etapa com a maior queda). Fecha intenção, etapa do funil, pronto quando, métrica de negócio com prazo e fora do escopo. Amplia a Rodada 10: o `grilling` fica com o Contexto e com o Chefe da startup. |
| — | **A entrada da cozinha continua sendo a issue.** Com o cartão aprovado, o Chefe abre a issue `tipo:feature`, `estado:triagem`, `origem:startup` no repositório do produto (campo em `empresa/briefing.md`). A Iris confere o grilling e não o repete, monta o brief e passa ao Fábio. Daí em diante, o git flow de sempre. Nova label `origem:startup`. |
| — | Depois da `main`, o Chefe e o Growth leem a métrica de negócio no prazo combinado e trazem o resultado ao canal Melhorias. |
| — | `cli/gerar-importacao-time` aceita vários canais (`canais`, com membros e líder) e `--so <chave>` para acrescentar um agente a um time já importado sem duplicar os outros. |

## Rodada 13 — 2026-12-03 (marketing de produto, estúdio e Google Drive)

| # | Decisão |
|---|---|
| — | **Marketing de produto entra no time de startup** (`times/startup/marketing.md`), a partir do bot Product Marketer do Grok: posicionamento, perfil de voz aprovado em cartão e o texto de cada peça, em variantes que o Growth testa e decide pelo número. Membro dos canais Startup e Melhorias. |
| — | **O Copy Humanizer não vira bot:** reescrever no tom do Adrian e tirar a "cara de IA" viram seções do papel de Marketing. Dois bots escrevendo texto disputariam a mesma tarefa. |
| — | **Estúdio, um time à parte com o Editor de vídeo** (`times/estudio/`), a partir do bot Video Editor do Grok: entrevista de estilo uma pergunta por vez, plano de edição em cartão antes de cortar, prévia em cartão, conferência da entrega com números (sincronia, −14 LUFS, falhas, arquivo, tela). Nunca publica e nunca altera o bruto. O Marketing manda roteiros por `estudio/pedidos/`. |
| — | **HyperFrames, não Remotion.** O HyperFrames é feito para agentes (HTML vira vídeo; skills, transcrição, legendas e ~450 blocos prontos), com licença Apache-2.0. O Remotion pede React e licença de empresa acima de 3 pessoas. Fica tudo no servidor: Parakeet transcreve, Kokoro narra, o Chrome headless renderiza, telemetria desligada. HeyGen, `auto run` e `cloud render` só com cartão. |
| — | **O Google Drive entra como pastas, não como conector.** O `servidor/drive.sh` roda no desktop com rclone e copia, sem nunca apagar, entre a pasta `Cozinha` do Drive do Adrian e `/data/OpenBot/Shared`. O token é de uma conta Google só dos bots, com acesso apenas a essa pasta, e fica fora do container. Descartados: Composio e Zapier (os dados passam por um terceiro) e um MCP com o login do Adrian (o bot veria o Drive inteiro). |
| — | `cli/gerar-importacao-time` aceita time sem canal (`"canais": []`) e, com `--so`, avisa em que canais existentes pôr o agente novo. |

## Rodada 14 — 2026-12-04 (PostHog)

| # | Decisão |
|---|---|
| — | **O PostHog é a ferramenta de dados de produto** ([estudo](estudo/posthog.md)). A estrutura fica pronta antes de existir produto; sem PostHog, os bots seguem com os CSVs. |
| — | **Skill de domínio `posthog`** (`dominios/posthog/`), a pedido do Adrian: plano de eventos como contrato (um módulo no código, nome fora da lista não compila), nomes `objeto_ação` em português, eventos mínimos do funil, dinheiro e conta saem do servidor, nada de dado pessoal, flag desligada por padrão. Falta o `eval`. |
| — | **Sem a chave, o SDK não inicia** e os eventos vão para o console: a prévia da `dev` não suja a produção, e o console é a prova do Dev. Depois da promoção, o Fábio confere pelo MCP que o evento chegou. |
| — | **Acesso só leitura, dado pelo Adrian no app.** Um MCP `posthog` com chave de um projeto e `x-posthog-read-only: true`, liberado para Chefe, Growth, Marketing, Produto, Atendimento e Financeiro (startup) e Iris e Fábio (cozinha). Jurídico, Dev e Verificador sem acesso. Nenhum bot dá acesso nem cria conta, chave, flag, experimento ou pesquisa: pede em cartão. |
| — | Gravação de sessão e pesquisas só ligam depois do parecer do Jurídico sobre o aviso de privacidade e o consentimento. |
| — | `cozinha.yaml` ganha `analytics` (`ferramenta`, `regiao`, `eventos`); o briefing da empresa ganha "Dados do produto". |

## Rodada 15 — 2026-12-04 (contexto dos bots)

| # | Decisão |
|---|---|
| — | **O Chefe da startup recebe a skill `grilling`**, que o papel dele já pedia: `servidor/ligar-instrucoes.py` liga skills por (time, papel) nos times à parte, que continuam sem as skills da cozinha. |
| — | **Decisão do time mora num arquivo, não na memória.** O OpenBot não tem memória de time e cada bot gravava a sua cópia. `Shared/startup/decisoes.md`, gravado pelo líder do canal depois do cartão; nada se apaga, a decisão nova substitui a antiga. Memória do bot só para o que é dele; nada de decisão, prazo, número ou acesso a ferramenta (vale também para a brigada e o estúdio). |
| — | **A issue também traz a resposta de volta.** A Iris comenta a dúvida na issue `origem:startup` com `estado:aguardando-adrian`; o Fábio comenta o que entrou na promoção; a rotina "Issues da cozinha" do Chefe (dias úteis, 9h30) leva os dois ao canal Melhorias, devolve na issue a resposta do Adrian dada em cartão e marca a leitura da métrica. Estado em `Shared/startup/cozinha.md`. |

## Rodada 16 — 2026-12-04 (skills por papel e mapa no Drive)

| # | Decisão |
|---|---|
| — | **A skill `desenho` sai da brigada.** Fica só nas máquinas do Adrian (`SO_NO_MAC` em `servidor/ligar-instrucoes.py`). Quem precisa ver um desenho é o time que monta campanha e funil. |
| — | **Skill de domínio dos times à parte vira skill de verdade.** `ligar-instrucoes.py` lê a tabela "Conhecimento de área" do README do time e liga em cada bot só as skills da linha dele. A tabela continua sendo a única fonte. |
| — | **Funil e campanha do time de startup vão para o MindMeister**, que é colaborativo: Growth, Marketing e Chefe desenham e ajustam o mesmo mapa. Entra pelo MCP oficial (`mcp.mindmeister.com`, beta), dado pelo Adrian no app só para esses três. Falta testar se o MCP edita um mapa que já existe. |
| — | **Mapa do OpenBot no Drive, gerado, não espelhado.** `servidor/mapa-agentes.py` escreve em `Shared/mapa` o que cada agente carrega (instruções, skills e origem, plugins, MCP, memórias, rotinas, pastas) e o `drive.sh` sobe para `Cozinha/Mapa`. Espelhar `/data/OpenBot` foi descartado: levaria clones de repositório de cliente e configurações dos bots. |

## Rodada 17 — 2026-12-04 (método no contexto, loop curto, fix + fuzz)

| # | Decisão |
|---|---|
| — | **O poteto-mode entra no contexto, não no texto.** Na issue #7 o Jax recebeu "comece com o poteto-mode" e nunca o abriu. Agora o `CLAUDE.md` gerado pelo `ligar-instrucoes.py` importa: Fábio e Jax, o poteto-mode inteiro (o Jax também o `worker.md`); Iris, `attack-the-premise` e `fix-root-causes`; Bigode, `prove-it-works` e `attack-the-premise`. Só a brigada: os times à parte não escrevem código. Onde o método e a cozinha divergem, vale a cozinha (aprovação é cartão). |
| — | **O check `cozinha / checar` prova que o método foi seguido.** `cli/checar-pr`, num workflow reutilizável do kitchen que cada projeto chama: objetivo no `## Why`, linha `Princípios:` com nomes do pstack, `Fuzz:` no `## Verification`, label de risco não abaixo do script. Em repositório privado no plano Free o GitHub não trava o merge: o Dev não dá merge com o check vermelho. |
| — | **Risco e fuzz saem de script.** `cli/classificar-risco` lê o `cozinha.yaml` e o semáforo e dá o piso; o agente só sobe, com motivo. |
| — | **Fix + fuzz em todo PR que toca tela ou API**, no Dev: até 10 min usando o app como usuário, corrige o que a mudança causou. Depois de 20 PRs seguidos de um projeto sem achado, o fuzz fica só para risco alto nele. |
| — | **Loop curto de melhoria.** `reflect` ao fim de toda issue, por quem trabalhou: skill do projeto vira PR direto; cozinha e domínio, cartão. `cli/livro-de-erros` abre a alavanca (`correct`) na 2ª ocorrência e marca reincidência. A rotina semanal fica com números, reincidência e verificação desatualizada. |
| — | **Registro de PRs e livro de erros no servidor, fora do kitchen público** (`Shared/melhoria/`): levam nome de repositório de cliente. O `cli/registrar-pr` escreve o registro a partir do GitHub, na varredura da Iris. |
| — | **Canais de entrada numa tabela** do README do time de startup: canal novo é uma linha. O Atendimento faz a triagem: bug → GitHub, ideia → Melhorias. |
| — | **A Iris entra no canal Melhorias** para cruzar cada melhoria com o backlog do GitHub. O Chefe continua liderando o canal e o grilling. O Adrian adiciona a Iris ao canal no app. |
| — | **Onboarding:** `docs/comece-aqui.md` (as cinco perguntas e o que configurar) e `cli/conferir-ambiente`, que confere tudo e lista o que ainda não existe. |

## Rodada 18 — 2026-12-04 (mapa de funil no MindMeister)

| # | Decisão |
|---|---|
| — | **O MCP do MindMeister edita mapa existente** (testado pelo Growth com `mm_changes_apply`): o canvas colaborativo da rodada 16 funciona. |
| — | **Padrão do mapa de funil em seis níveis**, do Adrian: Inbound/Outbound → canal de aquisição → foco → topo, meio e fundo → conteúdo com um objetivo → exemplo. Funil de vendas PLG troca as etapas por Landing page, Cadastro, Ativação, Checkout, Pagamento e Expansão. Fica em `funil-de-marketing/references/mapa-de-funil.md`. |
| — | **`cli/mapa-de-funil` confere o rascunho e gera uma única `mm_changes_apply`** com o mapa inteiro, com nós curtos e quebrados em linhas para o mapa respirar. |
| — | **Regras do MindMeister no time de startup:** plano grátis com 3 mapas, sem mapa de teste, edição em vez de mapa novo, índice em `Shared/startup/marketing/funis.md`, contar tudo o que criou. |

## Rodada 19 — 2026-12-04 (aprendizado automático do OpenBot)

| # | Decisão |
|---|---|
| — | **O "Aprendizado de habilidades" do OpenBot fica desligado** (configuração do servidor: `automatic`, o padrão, `ask` ou `off`). No modo automático a revisão em segundo plano criou a skill "Mapas no MindMeister" no Growth e a publicou na biblioteca, contradizendo o padrão do kitchen. O loop da cozinha (reflect por issue, livro de erros) não depende disso. O Adrian muda no app. |
| — | **Skill do time à parte também não é local:** regra no README do time; a skill do Growth foi desinstalada e apagada da biblioteca. |
| — | **`cli/conferir-skills` no `cli/testar`:** o OpenBot ignorava 10 skills de domínio por `: ` sem aspas na descrição. Corrigidas e travadas por teste. |
| — | **`cli/mapa-de-funil --manter-titulo`** para editar mapa existente (o MindMeister recusa regravar título igual). |

## Rodada 20 — 2026-12-04 (modelos de reserva)

| # | Decisão |
|---|---|
| — | **Todo agente tem modelos de reserva com troca automática** (recurso do OpenBot: no limite de uso ou erro do provedor antes de responder, troca para o primeiro disponível). Automática porque as rotinas rodam sem ninguém olhando. |
| — | **Ordem: o mesmo Claude pela cota do Google (provedor `antigravity`) e depois `gemini-4-neon`.** O Haiku não existe na Antigravity: quem usa Haiku cai para o Sonnet 5.5. Os agentes que já rodam em Gemini têm `gemini-4-neon` e depois o Claude Sonnet 5.5. |
| — | **Fora da reserva:** os modelos grátis do OpenCode (qualidade e destino dos dados desconhecidos). |
| — | **Quem configura é um bot** (`update_profile` com `backupModels`): o app só deixa mudar a reserva no computador que roda o agente. O `cli/conferir-ambiente` acusa agente sem reserva. |
| — | Risco aceito: nos agentes em Claude, as duas reservas são da Antigravity; se ela cair junto, não há terceira saída. |

## Rodada 21 — 2026-12-05 (nomes, volante e rota)

| # | Decisão |
|---|---|
| — | **Nome do bot é `Apelido (o que faz)`**: Iris (triagem), Fábio (plano e entrega), Jax (código), Bigode (verificação), Chefe (melhorias), Growth (funil e testes), Marketing (textos e peças), Produto (prioriza e consolida), Atendimento (clientes), Jurídico (riscos e LGPD), Financeiro (caixa e preço), Editor (vídeo), Designer (visual), RH (contratação). As regras seguem o papel (descrição), não o nome. |
| — | **A meta principal é MRR**, com valor e prazo no `visao.md` do produto (fora deste repositório). O primeiro produto é o SaaS de fidelidade real do Adrian, que vai ganhar um nome novo, e é nele que o PostHog entra primeiro. |
| — | **Volante semanal (Growth, segunda 9h):** o que está dando certo e exatamente o quê, o que está ruim, até 3 ajustes com base nos dados e o resultado dos testes anteriores. |
| — | **Revisão de rota mensal (Chefe, primeira segunda, 10h30, canal Startup):** fatos contra a meta e a visão, cada área diz o que está ruim e o que faria diferente, ajustes de direção. Pivô só como possibilidade, com fatos, se os resultados estiverem muito ruins pelo critério do `visao.md`; quem decide é o Adrian. Mentalidade: dar certo. |
| — | **Números:** painel por script (o placar, igual para todos) e MCP do PostHog para investigar o porquê. |

## Rodada 22 — 2026-12-05 (criativos e Mesa de criativos)

| # | Decisão |
|---|---|
| — | **O Editor vira "Editor (criativos)"** e continua no Estúdio, no Gemini (`gemini-4-hydrogen`, reservas `gemini-4-neon` e Claude Sonnet). Faz vídeo, imagem, carrossel, thumbnail e imagens da landing. |
| — | **Fluxo do criativo:** Growth decide o teste e as variantes → Marketing escreve texto e roteiro e abre o pedido (é o dono da peça) → Editor produz → Adrian aprova na mesa e publica → Growth mede pelo `utm_content`. O Chefe não entra: ele leva features para a cozinha. |
| — | **Imagem gerada por IA só para fundo, objeto e ilustração**; nunca pessoa, rosto ou depoimento. |
| — | **Mesa de criativos:** página à parte em que o Adrian vê o post em cada lugar (feed, Reels, YouTube), a thumb com camadas, o animatic e o link do vídeo, ajusta e aprova. Os lugares e campos ficam num arquivo de configuração da página, fácil de mudar. |
| — | **Sincronização da mesa pelo Drive:** o servidor empacota cada entrega (`servidor/mesa-criativos.py`, imagens reduzidas em base64) e o `drive.sh` sobe `Estudio/entregas`; a página grava a resposta e a thumb ajustada em `Estudio/aprovacoes`, que o `drive.sh` traz para o servidor e a rotina do Editor lê. |
| — | **Figma fica de fora por ora:** o conector do Figma no OpenBot exige o app do Figma instalado no computador que roda os agentes, e o servidor é Linux sem tela. |

## Rodada 23 — 2026-12-07 (time de loja)

| # | Decisão |
|---|---|
| — | **Time de loja à parte da brigada** (`times/loja/`), com um bot, a **Vitrine (anúncios e canais)**: anúncios em marketplaces, checagem diária, melhorias e canais novos de clientes. Os dados da loja ficam em `/data/OpenBot/Shared/loja/`, nunca neste repositório. |
| — | **A Vitrine altera anúncios com cartão aprovado:** preço, estoque, título, foto, descrição, criar, pausar ou reativar anúncio, responder comprador e agendar post. Exceção, só para este time, à regra de que o bot recomenda e a pessoa executa (Rodada 11). Um cartão vale para a mudança que ele descreve. |
| — | **Continua só com a pessoa:** senha e código, certificado digital, banco e pagamento, dados fiscais da empresa, termos, criar conta, gasto com anúncio, emitir ou cancelar nota, apagar anúncio e CAPTCHA. |

## Rodada 24 — 2026-12-07 (loja pessoal e vídeos de venda)

| # | Decisão |
|---|---|
| — | **O time de loja sai do `kitchen` para o repositório privado `kitchen-loja`**, porque cuida da loja pessoal do Adrian (Mercado Livre e TikTok Shop). O servidor o clona em `/data/kitchen-loja` e o atualiza com o `kitchen`; `gerar-importacao-time`, `ligar-instrucoes.py` e os mapas acham times nos dois. Os dados continuam em `/data/OpenBot/Shared/loja/`. |
| — | **A Vitrine pede vídeos de venda ao Editor (criativos)** por `estudio/pedidos/`, com `origem: loja`. Para esses pedidos, a Mesa de criativos é a única aprovação: o Editor não manda cartão de plano nem de prévia. |
| — | **Aprovou na Mesa, a Vitrine posta no TikTok** com o produto do TikTok Shop marcado, a legenda aprovada e a capa da Mesa, até 2 vídeos por dia, sem cartão novo. Exceção, só para vídeos da loja, à Rodada 13 (o Estúdio nunca publica) e ao cartão por post da Rodada 23. Impulsionar ou anunciar continua só com o Adrian. Outros canais (Reels, Shorts, Clips do Mercado Livre) ficam de fora por ora. |
| — | A Rodada 23 citava as Rodadas 11 e 13 para a regra "o bot recomenda, a pessoa executa"; a regra é da 11. |

## Backlog

- **Painel semanal por script** sobre a API do PostHog (chave pessoal só leitura no servidor, fora do
  container), depois de o PostHog entrar no primeiro produto.
- Outer loop via Linear (avaliar).
- Outer loop via WhatsApp e e-mail (Discord já entra como canal do grilling).
- Bot de customer support, caso surja um produto.
- Conectar outros provedores (Codex, Grok…) para comparação.
- **Bot designer no Gemini**: agente que recebe do Chef o trabalho visual (slides, materiais) junto
  com a skill de domínio `tarea`. Só depois de medir o Dev fazendo o mesmo trabalho, para comparar.
- Licença comercial do OpenBot antes do uso comercial.
- Serviço de contas próprio do OpenBot (Cloudflare Worker + Signal/TURN numa VPS), se um dia a conta
  oficial não servir. Antes, descobrir como fechar o cadastro.
- Gatilho imediato: GitHub Action entrando na tailnet como nó efêmero (`tailscale/github-action`).
- Chave do PostHog com escrita só de flags para o Dev, se criar flag à mão virar gargalo.
- Provas de portfólio: log falha → ferramenta, métricas públicas, GIFs/vídeos, issues e PRs públicos.
