# Perguntas e respostas da cozinha

Dúvidas que tirei ao montar a cozinha, para estudar e explicar depois. Cada resposta curta, com o
detalhe nos arquivos citados.

---

## OpenBot

### Como o OpenBot funciona com o meu desktop?

O **servidor é o meu desktop**. O OpenBot roda nele, num container Docker, e é lá que os agentes
trabalham (arquivos, código, git, testes, navegador). A nuvem do OpenBot (openbot.run) só cuida da
**conta** (login por código no e-mail) e da **conexão**: o Signal apresenta o app ao servidor e o
TURN repassa os pacotes cifrados quando não há caminho direto. O app (Mac, iPhone, web) é só a tela.

### O que é o "provider" Claude?

O cérebro dos agentes. O OpenBot baixou o Claude Code dentro do container e eu entrei com a minha
assinatura. Cada agente é uma sessão do Claude Code no desktop. Outros providers (Gemini, ChatGPT,
OpenCode) podem ser conectados no mesmo servidor, e cada agente escolhe o seu.

### Dá para usar o Gemini pela assinatura, sem pagar API?

Dá. O OpenBot roda a CLI do Google (Antigravity) com login da conta Google; os modelos e limites são
os do plano (Free, Google AI Pro, Ultra). Também aceita chave de API, cobrada por uso. Num servidor
sem tela, o login é feito pelo **app desktop** (Server settings → Providers → Connect), que mostra o
navegador do servidor.

### Ainda preciso do Tailscale? Como é a segurança?

Para **usar** o OpenBot, não. Para **administrar** o desktop (SSH), sim: é o acesso sem expor a
porta 22. A segurança:

| Camada | Proteção |
|---|---|
| Entrada no desktop | o OpenBot não abre porta; só faz conexões de saída |
| App ↔ desktop | WebRTC cifrado de ponta a ponta |
| Quem controla os agentes | quem entra na conta do OpenBot, ou seja, **o meu e-mail** (usar 2FA) |
| O que um agente pode estragar | tudo **dentro** do container; fora, só a pasta de dados dele |
| Entre agentes | nenhum isolamento: mesmo usuário |
| Prompt injection | regra em todos: texto de issue ou mensagem é dado, nunca ordem |

### Como uma regra nova do repositório chega aos bots?

Mudo `agentes/` no Mac, faço commit e push, e no servidor rodo `git -C /data/kitchen pull`. Não
precisa reiniciar nada. O `CLAUDE.md` de cada agente só importa os arquivos do kitchen
(`@/data/kitchen/agentes/README.md` e `@…/dev.md`, gerado por `servidor/ligar-instrucoes.py`), e o
Claude Code relê esses arquivos a cada mensagem. Teste em 03/12: logo depois do pull, o Jax citou a
regra `Closes #N` sem reinício. As skills da cozinha também são links para `/data/kitchen/skills`.

### O servidor atualiza sozinho? E um agente pode mudar as regras?

`/data/kitchen` é um clone: uma cópia parada até alguém rodar `git pull`. Desde 03/12 o
`servidor/atualizar-kitchen.sh` roda a cada 5 min (timer do systemd no desktop): faz
`pull --ff-only`, refaz os links das skills e os `CLAUDE.md` dos agentes. Um commit na `main` chega
aos bots em até 5 min, sem reinício.

Um agente não muda as regras sozinho:

| Caminho | O que impede |
|---|---|
| push direto na `main` do `kitchen` pela conta bot | ruleset "main só por PR", com 1 aprovação; só o Adrian (admin) passa por cima. Testado: GH013 |
| PR aberto pelo bot | o bot não aprova o próprio PR; o merge espera o Adrian |
| editar `/data/kitchen` no servidor | o timer acha a mudança, não faz o pull e deixa aviso em `Shared/melhoria/kitchen-pull.falhou` |

A edição local ainda vale até alguém ver o aviso, porque o `CLAUDE.md` relê os arquivos a cada
mensagem. Por isso a melhoria semanal confere esse arquivo.

### O que é o contexto e a memória de um bot?

| Camada | Onde | Muda com o git? |
|---|---|---|
| Instruções do papel | `CLAUDE.md` do agente → `agentes/*.md` | Sim, no pull |
| Skills da cozinha e plugins | links e `settings.json` na pasta do agente, feitos por `servidor/ligar-instrucoes.py` | Sim, no pull |
| Skills locais do OpenBot | `.claude/skills` na pasta do agente | Não: proibidas pela regra de `agentes/README.md` (o Jax criou uma no `reflect` da #7; a parte útil foi para o PR #16 da loja-mini) |
| Conversa | uma sessão longa por agente, resumida quando enche | Não |
| Estado comum | `Shared/`: varredura, livro de erros, planos | Não |

O OpenBot inicia o Claude Code com `--setting-sources=project,local`: vale a pasta do agente, não
`/data/.claude`. Até 03/12 os agentes não tinham as skills da cozinha nem os plugins, e liam os
arquivos à mão. O `ligar-instrucoes.py` passou a ligar tudo na pasta de cada um.

O Claude Code não grava a pasta `memory/` dele nos agentes, mas o **OpenBot tem memória própria**
por agente e por canal (próxima pergunta), e o bot grava nela sozinho. O que deve durar vira regra no
kitchen, decisão em `docs/decisoes.md` ou num `decisoes.md` do time, skill no repositório do projeto
ou linha em `Shared/`; a conversa é rascunho e a memória fica só com o que é do próprio bot.

### Os bots têm memória por time? Discutem comigo pelo canal?

**Não existe memória de time no OpenBot.** Existem duas memórias, além das instruções que vêm dos
arquivos (o `CLAUDE.md` de cada agente importa o README do time e o arquivo do papel):

| Memória | De quem | Como entra |
|---|---|---|
| Do agente | de um bot só | as "manuais" vieram do `time.json` na importação (uma cópia em cada bot); as "automáticas" o próprio bot grava durante a conversa |
| Do canal | de um canal | as do `time.json`, na importação |

A memória "essencial" vai em toda conversa; a "pesquisável" só quando o assunto aparece. Como cada
bot grava a sua, a mesma decisão vira várias cópias, cada uma com um texto, e nada avisa quando uma
fica velha (em 04/12, cinco bots tinham o plano anual, cada um de um jeito, e o Growth "lembrava" de
um acesso à Vercel que já tinha sido tirado). Por isso, a decisão do time mora em
`Shared/startup/decisoes.md`, gravada pelo líder do canal depois do cartão, e a regra está em
`times/startup/README.md` ("Decisões e memória") e em `agentes/README.md`. Memória errada se apaga
pelo app.

**Discutem comigo pelo canal, sim.** Cada canal tem um líder:

| Canal | Líder | Para |
|---|---|---|
| Cozinha | Iris | pedidos de código: grilling de feature, brief, aviso de prévia |
| Startup | Produto | perguntas de negócio: cada área responde e o Produto consolida |
| Melhorias | Chefe | ideias de feature: discussão com os dados e grilling |

O Editor de vídeo não tem canal: fala comigo no chat dele. Aprovação é sempre um cartão.

### Como a memória funciona por dentro? Tem um provedor? O Fábio ou o Chefe mudam a de outro bot?

**Não é um arquivo `.md` nem um serviço de fora.** Cada memória é uma linha de texto (até 500
caracteres) numa tabela do banco SQLite do próprio OpenBot (`openbot.db`), com o dono, a origem
(`manual`, quando veio de mim ou da importação; `automatic`, quando o bot gravou) e a inclusão:

| Inclusão | Como chega ao bot |
|---|---|
| `essential` | vai no prompt de toda conversa, dentro de um orçamento de tamanho |
| `searchable` | só quando o bot procura: busca por **palavra** (índice FTS5 do SQLite), não por sentido |

O bot mexe na memória por ferramentas do OpenBot, e todas agem **só na dele**: `remember` (grava ou
corrige), `forget_memory`, `search_memories`, `list_memories` e `set_memory_inclusion`. A mudança só
vale se o turno terminar bem. A escolha que eu fizer no app (essencial ou pesquisável) o bot não muda.

**O Fábio e o Chefe não mudam a memória de outro bot:** não há ferramenta para isso. O que existe para
um grupo é a **memória do canal** (`channel_remember`, até 32 por canal): qualquer membro grava um fato
que todos do canal guardam, na hora. É o mais perto de uma memória de time, mas só vale dentro do
canal e também envelhece. Por isso a decisão do time fica em `decisoes.md` e, no máximo, a memória do
canal aponta para o arquivo.

**Provedor de fora:** o catálogo de plugins tem o Supermemory (memória numa conta própria na nuvem
dele), que não está instalado. Não precisamos: o que deve durar já mora em arquivo versionado
(kitchen) ou em `Shared/`.

### Como a cozinha conversa com a startup?

Pela **issue**, nos dois sentidos. Nenhum bot de um time fala direto com o outro: a issue fica
registrada, tem dono e passa pela minha aprovação.

- **Ida:** o Chefe abre a issue `origem:startup` no repositório do produto; a Iris acha na varredura
  de hora em hora e a brigada segue o fluxo.
- **Dúvida:** a Iris comenta na issue o que falta e marca `estado:aguardando-adrian`. A rotina do
  Chefe (dias úteis, 9h30) leva ao canal Melhorias, eu respondo em cartão e o Chefe comenta a
  resposta na issue; o comentário muda a issue e a Iris retoma.
- **Volta:** na promoção para a `main`, o Fábio comenta em cada issue `origem:startup` o que entrou.
  A rotina do Chefe conta no canal e marca com o Growth o dia de ler a métrica.

### Como os bots acessam o Google Drive?

O OpenBot não tem conector do Google: no catálogo de plugins só há o Composio e o Zapier, que levam os
dados por um terceiro. Um servidor MCP com o login da minha conta deixaria o bot ver o meu Drive
inteiro. Por isso o Drive entra **como pastas**: o `servidor/drive.sh` roda no desktop (fora do
container) e copia, a cada 2 min, entre uma pasta "Cozinha" do Drive e `/data/OpenBot/Shared`. O
token fica no desktop, onde os bots não chegam, e é de uma **conta Google só dos bots**, que enxerga
apenas a pasta compartilhada com ela. Sempre copia e nunca apaga.

| Drive (`Cozinha/`) | Servidor (`/data/OpenBot/Shared/`) | Sentido |
|---|---|---|
| `Estudio/brutos` | `estudio/brutos` | desce: o vídeo que eu gravo |
| `Estudio/entregas` | `estudio/entregas` | sobe: o vídeo pronto |
| `Startup/para-o-time` | `startup/drive` | desce: planilhas e documentos (Docs, Sheets e Slides chegam como docx, xlsx e pptx) |
| `Startup/rascunhos` | `startup/marketing/rascunhos` | sobe: os rascunhos do Marketing, para ler no celular |

Como ligar (uma vez):

1. Criar uma conta Google para os bots.
2. No meu Drive, criar a pasta `Cozinha`, compartilhar com a conta dos bots como **Editor** e copiar
   o ID da pasta (o fim do link, depois de `folders/`).
3. No [Google Cloud Console](https://console.cloud.google.com), num projeto novo: ativar a **Google
   Drive API**; na tela de consentimento OAuth, tipo Externo, pôr a conta dos bots como usuária e
   **publicar o app** (em "Teste", o token expira em 7 dias; o aviso de "app não verificado" é
   normal para uso próprio); criar uma credencial **ID do cliente OAuth → App para computador** e
   anotar o client_id e o client_secret.
4. No Mac: `brew install rclone` e `rclone authorize drive <client_id> <client_secret>`. Entrar com a
   **conta dos bots** e copiar o token que aparece no terminal.
5. No desktop: `~/kitchen-servidor/drive.sh --configurar` (cola o ID, o cliente e o token) e
   `~/kitchen-servidor/drive.sh --instalar` (liga o timer). Para conferir, `--status`.

Uma pasta nova no Drive entra como uma linha na função `pastas` do script.

### Quem controla o acesso dos bots ao PostHog? Preciso criar as credenciais antes?

Quem controla sou eu, no app do OpenBot: cada servidor MCP tem a lista dos agentes que podem usá-lo
(como fizemos com a Vercel). Nenhum bot, nem o Chefe da startup nem o Fábio, dá acesso a si mesmo ou
a outro: quem precisa pede em cartão. Um bot que distribui acesso seria o elo fraco se fosse enganado
por um texto malicioso.

As credenciais não precisam existir agora. A estrutura já está pronta: a skill de domínio `posthog`
(como instrumentar), o que cada bot lê (`times/startup/README.md`, "Dados do produto") e os campos
no `cozinha.yaml` e no briefing. Sem PostHog, os bots seguem com os CSVs. Quando houver produto:

1. Criar a conta no PostHog (escolher EUA ou UE) e um projeto para o produto.
2. A **chave do projeto** (`phc_…`, pública) vai na variável de ambiente do produto na Vercel. O Dev
   instala o SDK seguindo a skill, com o domínio `posthog` no `cozinha.yaml`.
3. Uma **chave pessoal** com o modelo "MCP Server" (só aquele projeto) vira o servidor MCP `posthog`
   no OpenBot, com o cabeçalho `x-posthog-read-only: true`.
4. No app, liberar esse MCP só para Chefe, Growth, Marketing, Produto, Atendimento e Financeiro (time
   de startup) e para a Iris e o Fábio (cozinha). O Jurídico, o Dev e o Verificador ficam sem.

Criar flag, experimento ou pesquisa no PostHog continua comigo, depois do cartão.

---

## Domínio

### O que é domínio?

Conhecimento de uma **área** que vale em **vários projetos** e que um especialista tem, mas o modelo
não tem por padrão ou erra. Pode ser técnico (Qlik, Supabase) ou de negócio (finanças públicas,
nutrição). **Cliente não é domínio**: o que é de um cliente é projeto.

### Como separo cozinha, domínio e projeto?

| Camada | Pergunta | Onde mora |
|---|---|---|
| Cozinha | *Como* trabalho? | `kitchen/skills/` (global) |
| Domínio | *O que saber* sobre a área? | `dominios/` (instalado por projeto) |
| Projeto | O que é verdade *só aqui*? | no repositório do projeto |

Teste: trocou de projeto e continua valendo? Não → projeto. Trocou a forma de trabalhar e continua?
Sim → não é cozinha. O modelo já faz bem sem ajuda? Então não vira skill.

### Como as skills chegam a cada bot? E por que o pstack não abre pela ferramenta Skill?

| Tipo | Fonte | Como chega | Quem recebe |
|---|---|---|---|
| Padrão do OpenBot | o app | instaladas pelo app | todo agente (openbot-data, site-hosting, skill-creator) |
| Cozinha (como trabalhar) | `kitchen/skills/` | link em `.claude/skills`, por `servidor/ligar-instrucoes.py` | brigada: `verificar-entrega`; o `desenho` fica só no Mac |
| pstack (método) | plugin em `/data/.claude/plugins` | plugin ligado no `.claude/settings.json` do agente | brigada; os bots **leem** o arquivo |
| Matt Pocock | plugin, desligado | link só da skill escolhida | `grilling`: Iris e o Chefe da startup |
| Domínio de projeto | `dominios/` e `kitchen-dominios` | **cópia** em `<projeto>/.claude/skills`, pelo `sincronizar-dominios` | quem trabalha naquele clone, só ali |
| Domínio de time | `dominios/` | link, pela tabela "Conhecimento de área" do README do time | cada bot só as da linha dele |
| Do projeto | o repositório do projeto (`verify-<projeto>`) | vem no clone | quem trabalha no clone |
| Do agente | biblioteca do OpenBot ou criada por ele | instalada pelo app | só aquele agente (ex.: RH Hiring) |

O pstack não abre pela ferramenta Skill porque 58 das 59 skills dele trazem
`disable-model-invocation: true`: a autora as fez para **uma pessoa** chamar (`/pstack:reflect`), não
para o modelo decidir sozinho. No OpenBot não há quem digite o comando, então o papel manda o bot ler
o `SKILL.md` e seguir (`agentes/README.md`). O efeito é o mesmo; muda só quem dispara.

Domínio de projeto é cópia e por projeto (vale só onde o `cozinha.yaml` declara); domínio de time é
link e por papel, porque o time não trabalha dentro de um repositório.

### Só os bots da cozinha têm o poteto-mode? E quem lidera o canal Melhorias?

Só a brigada, que escreve código: Fábio e Jax com o poteto-mode inteiro, Iris e Bigode com os
princípios do trabalho deles. Os times à parte (startup, estúdio) não recebem, porque recomendam e não
mexem em código. No canal Melhorias quem lidera continua sendo o Chefe; a Iris está lá só para cruzar
cada melhoria com o que já existe no GitHub.

### Por que skill em vez de um bot por área?

Um agente genérico + uma skill de domínio = um especialista. O mesmo Dev vira especialista em Qlik
quando o projeto declara `dominios: [qlik]`, e em Supabase em outro projeto. A brigada continua com
4 agentes; quem cresce é a biblioteca de domínios.

### O que uma skill de domínio tem?

`SKILL.md` curto (quando usar, o que o modelo erra), `references/` (detalhe lido sob demanda),
`scripts/` (a parte mecânica, como conferir números contra a fonte), como **provar** que o trabalho
está certo, e `evals/` (o resultado com e sem a skill). "Validada" = o resultado do eval guardado.

### Um projeto pode ter mais de um domínio?

Pode. O `cozinha.yaml` aceita uma lista, por exemplo `dominios: [qlik, tarea]`, e o Dev recebe as
duas skills. Cada domínio responde a uma pergunta diferente: `qlik` diz como fazer no Qlik e
`tarea` diz como a Tarea entrega.

### A Tarea é domínio? Cliente não era projeto?

É domínio, porque a Tarea não é cliente: é **a casa** que entrega para vários clientes. O padrão dela
(marca, slides, modelo de plano) vale em todos os projetos da Tarea, e o modelo não sabe disso
sozinho. Isso passa no teste de domínio. O cliente (prefeitura, consórcio) continua sendo projeto.

### Como o bot sabe que um projeto é Qlik da Tarea?

Ele não adivinha: está escrito no `cozinha.yaml` da raiz do projeto (`dominios: [qlik, tarea]`). Quem
escreve sou eu, ao ligar o projeto à cozinha. Se o projeto ainda não tem `cozinha.yaml`, o Contexto
pergunta no grilling e o arquivo entra no primeiro PR. O Chef lê o arquivo, e o
`sincronizar-dominios` instala as skills listadas no repositório do projeto.

### Dá para guardar os domínios direto em `/data/.claude/skills` no servidor?

Não como fonte. Essa pasta é onde as skills ficam **instaladas** para uso, não onde moram:

- é **global**: tudo o que está lá vale em todo projeto, e domínio é por projeto;
- não tem histórico nem backup (um SSD só), e um agente poderia mudar uma skill sem PR;
- o Mac não teria as skills.

A fonte é um repositório git, clonado no servidor como o `kitchen` (`/data/kitchen-dominios`). Daí
o `sincronizar-dominios` copia para cada projeto as skills que ele declara.

### Por que não um bot designer, para o Chef passar os slides para ele?

Porque o designer precisaria da mesma skill da Tarea, e um agente a mais só acrescenta uma passagem
de bastão. O Chef escreve no plano "slides com a skill `tarea`", o Dev gera e a verificação confere
o resultado visualmente. Um agente separado só se justifica quando há algo que o Dev não tem: outro
modelo melhor para o trabalho visual, ou duas tarefas em paralelo. Isso se mede antes de decidir.

---

## GitHub e PRs

### Por que não uma chave de acesso (deploy key) para o servidor?

Uma deploy key só faz `git clone` e `git push`. Ela não abre PR, não comenta e não lê issues, porque
isso é a API do GitHub, que pede uma conta. Por isso o servidor entra como a **conta bot**: ela é
convidada só para os repositórios da cozinha e faz tudo o que um colaborador faz neles.

### Como vou de "eu aprovo cada PR" para merge automático?

Em duas fases. **Fase 1:** a regra é eu aprovar cada PR, e cada um vira uma linha no registro de
PRs (no servidor, escrito pelo `cli/registrar-pr`) dizendo se concordei. **Fase 2:** quando um tipo de mudança atinge a escada
(≥ 20 PRs amostrados, 0 escapes, verificação correta ≥ 95 %), o bot passa a dar merge sozinho nesse
tipo, e eu continuo provando por amostragem.

Num repositório privado com o plano Free, o GitHub não deixa travar a `main` (branch protection é
do Pro). Até lá, a regra da fase 1 é garantida pelas instruções dos agentes e pela melhoria semanal,
que acusa qualquer merge feito sem a minha aprovação.

### Como a issue fecha quando o PR que a corrige entra na main?

O Dev começa o corpo do PR com `Closes #N`. No merge para a branch padrão, o GitHub fecha a issue
sozinho e liga uma à outra. As palavras têm de ser as do GitHub em inglês (`Closes`, `Fixes`,
`Resolves`): "Fecha #7" não conta, e foi por isso que a #7 ficou aberta depois do merge do #14. PR
que só resolve parte de uma issue usa `Refs #N`, que liga sem fechar. Fechar o PR sem merge não
fecha nada. A regra está no passo 5 de `agentes/dev.md`.

---

### Dá para aprovar com um botão, sem digitar "ok"?

Dá. O OpenBot dá aos agentes a ferramenta `ask_ui`, que mostra um cartão no chat: um `confirm` com
Aprovar/Recusar para uma decisão, ou um formulário com um Aprovar/Não aprovar por item para uma
lista (como a do `reflect`). A regra está em `agentes/README.md`: pedido de aprovação é cartão, e só
quem vai executar pede.

## O trabalho de um pedido

### O que o Dev recebe?

Quatro camadas ao mesmo tempo:

| Camada | De onde vem | Muda quando |
|---|---|---|
| Fluxo (como trabalhar) | pstack + skills da cozinha | nunca, entre projetos |
| Domínio (o que saber) | skill de domínio, pelo `cozinha.yaml` | o projeto é de outra área |
| Projeto (o que é verdade aqui) | `CLAUDE.md` e `verify-<projeto>` do repositório | muda o repositório |
| Contexto (o que fazer agora) | brief do Contexto + plano do Chef | a cada pedido |

### O que é o brief?

O texto que o Contexto entrega ao Chef depois do grilling (feature nova, projeto novo) ou direto da
reprodução (bug): projeto, pedido, intenção em uma frase,
**pronto quando** (cada critério diz onde e como observar), fora do escopo, reprodução com
evidência, relatos agrupados. Modelo em `agentes/contexto.md`.

### O que é o `cozinha.yaml`? E o que é YAML?

YAML é um formato de texto para configuração: `chave: valor`, `- item` para listas, a indentação
mostra o que está dentro do quê, `#` é comentário. O `cozinha.yaml` fica na raiz de cada projeto e
só **declara**: domínios, skill de verificação, o que é risco alto. Quem lê são os scripts e o Chef.
Modelo em `modelos/cozinha.yaml`.

### E o `CLAUDE.md` do projeto?

É **texto para o agente**: regras e fatos daquele repositório (como subir, como testar, o que não
mexer). O `cozinha.yaml` é para a máquina; o `CLAUDE.md` é para o agente ler.

### O Dev lê o repositório inteiro a cada chamada?

Não. Começa com pouco: o `CLAUDE.md` do workspace dele (que importa as regras da cozinha), o nome e a
descrição de cada skill, e o brief + plano. O resto ele lê sob demanda: os arquivos que o plano
aponta, o conteúdo de uma skill quando a aciona, o `CLAUDE.md` do projeto quando entra no
repositório. Por isso o plano do Chef importa: ele diz onde olhar.

---

### Como começa um projeto novo? O Chef cria o repositório?

Não. Quem cria o repositório é o Adrian, na conta dele: a conta bot só criaria repositórios no nome
dela. Depois disso:

1. O Adrian convida a conta bot com escrita e põe o topic `cozinha` no repositório. A varredura do
   Contexto pega todo repositório com esse topic; não há lista para editar.
2. Na varredura seguinte (até 1 hora), o Contexto vê que falta o `cozinha.yaml` e roda
   `cli/iniciar-projeto`: cria a `dev`, aplica as labels e abre a issue de início. O grilling dela
   fecha os domínios, como o app sobe sem segredos e o que é risco alto; o primeiro PR do Dev cria o
   `cozinha.yaml` e a `verify-<projeto>`, e chega à `main` pela promoção.
3. O Chef roda `cli/sincronizar-dominios`, que copia para o projeto as skills dos domínios declarados.
4. O Dev cria a skill `verify-<projeto>` com o `create-verification-skill` do pstack antes da
   primeira prova.

O topic fica no GitHub, não num arquivo do `kitchen`, porque o `kitchen` é público e o nome do
repositório de um cliente não pode aparecer nele.

### O README é por time ou por projeto? Como o bot monta o contexto?

Por **time** (grupo de agentes): `agentes/README.md` são as regras da brigada de código, em qualquer
projeto; `times/startup/README.md`, as do time de startup. O que é de um **projeto** mora no projeto:
para a brigada, no repositório dele (`cozinha.yaml`, `CLAUDE.md`, `verify-<projeto>`, domínios); para
o time de startup, nos dados da empresa (hoje a fictícia, em `times/startup/empresa/`; uma empresa
real teria os dados num lugar privado, nunca no `kitchen`).

A cada tarefa o bot junta, de cima para baixo:

| Camada | Onde | Muda |
|---|---|---|
| Quem sou | descrição no OpenBot (só aponta para os arquivos) | nunca |
| Regras do time | `README.md` do time | por PR |
| O meu papel | `<papel>.md` | por PR |
| O projeto | repositório do projeto / dados da empresa | a cada projeto |
| Fatos | memória do OpenBot (dono, onde fica a cozinha) | raramente |
| A conversa | o chat atual; some com `new-chat` | a cada tarefa |

Como chega ao bot: o `servidor/ligar-instrucoes.py` grava na pasta de cada agente um `CLAUDE.md` com
`@` para o README e o arquivo do papel (da brigada em `agentes/`, de um time em `times/<time>/`), e o
Claude Code relê esses imports a cada mensagem. O papel sai do caminho que a descrição cita; agente
de time fica com os plugins desligados.

### Preciso atualizar a descrição dos bots no OpenBot quando uma regra muda?

Não. A descrição de cada bot e as instruções de cada canal só dizem quem ele é e mandam ler os
arquivos do kitchen (`agentes/` ou `times/<time>/`), que são a fonte da verdade. A regra muda por PR
no arquivo, o servidor puxa em até 5 min e o bot lê a versão nova na próxima tarefa. A memória do bot
guarda só fatos (quem é o dono, onde fica a cozinha), nunca regra.

### Por que o topic `cozinha` no repositório?

É como a varredura sabe quais repositórios são projetos da cozinha, sem lista. A conta bot é
colaboradora em vários repositórios, e nem todos devem ser varridos. Uma lista ficaria no `kitchen`,
que é público, e exporia o nome dos clientes; o topic fica no próprio repositório, que é privado.
Entrar ou sair da brigada é pôr ou tirar o topic.

### E um projeto num domínio novo?

O domínio vira skill pelo caminho de `dominios/README.md`. O Chef abre a issue
`criar skill de domínio: <área>` no `kitchen`, o Adrian aprova, o Dev escreve a skill e o `eval`
compara a mesma tarefa com e sem ela. Só entra se ganhar: em `dominios/` se puder ser pública, no
`kitchen-dominios` se tiver padrão de trabalho próprio. Enquanto a skill não existe, a tarefa segue
sem ela, e a lacuna fica registrada. O caminho ainda não foi testado na prática (Q25).

### Como uma mudança chega à produção (git flow)?

[![Git flow da cozinha](../git-flow.png)](../git-flow.excalidraw)

Todo projeto tem `dev` (teste) e `main` (produção). O Dev abre o PR para a `dev` com `Refs #N` e
dá o merge ele mesmo, com CI e prova verdes (em risco alto, depois do APROVADO do Verificador). O
Chef traz ao Adrian o roteiro de teste: como abrir a `dev` rodando em localhost e o que conferir em
cada mudança. Quando o Adrian diz que testou, o Chef abre o PR de promoção
`dev` → `main` com `Closes #N`, e só dá o merge com uma review APPROVED da conta do Adrian. O Adrian
aprova no GitHub ou diz ao Claude Code ("aprovo a promoção #20"), que publica a review pela conta
dele. Mensagem no chat do OpenBot não vale: o GitHub confere de quem é a review.

### Como eu testo a dev sem rodar nada no meu Mac, inclusive no celular?

Pelo link da prévia. O Chef sobe a `dev` no servidor e roda `cli/previa abrir <porta>`, que põe um
encaminhador numa vaga de 8800 a 8809 na frente do app. O container publica as vagas só no
localhost do servidor, e o `tailscale serve` (`servidor/previa-tailnet.sh`) as entrega em HTTPS aos
aparelhos da tailnet: o link abre no Mac e no iPhone com o Tailscale ligado, e em nenhum outro
lugar. Funciona com qualquer projeto, porque o app continua escutando só em localhost. O roteiro
também traz prints em tamanho desktop e celular (`cli/print-tela`).

### Como são as labels?

`grupo:valor`, em português, uma cor por grupo, definidas em `modelos/labels.json`:

| Grupo | Valores | Quem marca |
|---|---|---|
| `tipo` (azul) | bug, feature, melhoria, alavanca, dominio | Contexto; Chef em `dominio` |
| `estado` (amarelo) | triagem, aguardando-adrian, pronta, em-andamento, em-revisao | Contexto até `pronta`; depois o Dev |
| `risco` (laranja) | normal, alto | Dev, no PR |
| `origem` (azul-claro) | follow-up, reflect | quem abre a issue |

`cli/padronizar-labels --cozinha` deixa todos os repositórios iguais (prévia sem `--aplicar`).

## Verificação

### Por que o `ui.mjs` não usa o navegador do próprio bot, em vez de instalar o Chrome?

Porque o navegador do OpenBot fica dentro do app e só é acessível pelas ferramentas do agente
(clicar, ler, tirar print), uma chamada por vez. Ele não abre uma porta de depuração (DevTools) para
um script se conectar. O `ui.mjs` é um script: ele sobe o próprio Chrome e roda os passos sozinho,
sempre do mesmo jeito, e grava os prints em `verify/evidence/`.

| | Navegador do bot | Chrome no container |
|---|---|---|
| Quem dirige | o agente, clique a clique | o script `ui.mjs` |
| Repetível | não: cada rodada é um pouco diferente | sim: os mesmos passos |
| Prints em `verify/evidence/` | não | sim |
| Custo | nenhum | instalar o Chromium no container (algumas centenas de MB no HD) |

O navegador do bot serve de plano B. Para a prova de tela ser repetível, o certo é ter o Chromium
no container.

## Melhoria contínua

### Como o ambiente melhora sozinho?

Três ciclos do pstack. Nenhum edita sozinho: propõem e esperam aprovação.

| Ciclo | Quando | Olha | Produz |
|---|---|---|---|
| `reflect` | fim de uma sessão | o transcript daquela conversa | edições nas skills usadas |
| `correct` | erro que aparece pela 2ª vez | histórico de commits, reverts, correções | regra que impede o erro + tabela "regra → quem garante" no `CLAUDE.md` |
| `maintain-verification-skill` | periódico | o `verify-<projeto>` contra o app real | no máximo 1 PR corrigindo o mapa |

### Como funciona o `reflect`?

Lê o transcript inteiro e procura: correções que dei, comandos que o agente teve de descobrir,
contexto que eu dei e ele poderia ter buscado, checagens puladas, skill que deveria ter disparado.
Só guarda o que vale em seis meses, muda o que o próximo agente faz e cabe numa skill usada.
Entrega Aceito / Rejeitado / Backlog e espera aprovação. O que um script resolveria vai para
Backlog, não para texto.

### Como o `correct` sabe que um erro apareceu pela segunda vez? Quem vigia?

No pstack, ninguém vigia e não há memória: cada vez que o `correct` roda, ele relê o histórico e
decide ali o que se repetiu. Na cozinha isso ganhou duas peças:

- **Um agente que olha a semana:** a rotina **melhoria semanal** do Chef, toda sexta às 16h
  (`agentes/rotinas/melhoria-semanal.md`).
- **Um livro de erros** (`/data/OpenBot/Shared/melhoria/erros.tsv`, no servidor): uma linha por
  ocorrência, com um nome de classe estável. Duas linhas da mesma classe = vira proposta de regra.
  Uma classe que já tem regra e aparece de novo = **reincidência**: a regra não segura e sobe de nível.

### Onde fica a lista de alavancas a construir?

Em **issues com a label `tipo:alavanca`** no repositório de destino (o projeto, o `kitchen` ou os
domínios). Mudança de skill, `CLAUDE.md` ou doc vai com a label `tipo:melhoria`. As duas passam pelo
fluxo normal, sem grilling (a aprovação por cartão já fixou o pedido): Contexto → Chef → Dev.

### Quem atualiza o `CLAUDE.md`, as skills e os docs?

| O que | Quem | Como |
|---|---|---|
| `CLAUDE.md` do projeto | o Dev, no mesmo PR, quando a tarefa muda um fato do projeto; o `correct`, com a tabela de regras | PR, eu aprovo |
| `verify-<projeto>` | `reflect` e `maintain-verification-skill` | 1 PR |
| Skills da cozinha | `reflect` | PR no `kitchen` |
| Skills de domínio | `reflect` + eval com e sem a skill | PR nos domínios |
| `docs/decisoes.md` | eu, com o grilling | só eu decido |
