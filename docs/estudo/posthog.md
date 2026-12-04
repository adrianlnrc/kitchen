# PostHog

O que o PostHog faz e onde ele entra na cozinha. Lido em [posthog.com/docs](https://posthog.com/docs)
em 2026-12-04. O que a documentação não confirmou está marcado.

## O que é

Uma plataforma de dados de produto, de código aberto, com preço por uso: você instala um SDK no
produto e ele registra o que cada pessoa faz (eventos). Em cima desses eventos vêm vários produtos,
cada um com uma cota grátis por mês. É a ferramenta que a aula de funil citava para "rastrear cada
etapa" ([estudo](funil-de-vendas.md)).

## Os produtos

| Produto | O que faz | Grátis por mês |
|---|---|---|
| **Product analytics** | Tendências, funis, caminhos, retenção, ciclo de vida; painéis e alertas | 1 milhão de eventos |
| **Web analytics** | Visitantes, páginas, origem do tráfego (UTM, referência, clique de anúncio), metas de conversão, mapas de calor | junto com o anterior |
| **Marketing analytics** (beta) | Importa o gasto dos anúncios (Google, Meta, TikTok, LinkedIn e outros) e cruza com as conversões pelo `utm_campaign`: custo, CPC, CTR e custo por conversão por campanha | junto com o web analytics |
| **Session replay** | Grava a sessão da pessoa (cliques, rolagem, erros do console e da rede) para assistir depois. O que ela digita é mascarado por padrão | 5 mil gravações |
| **Feature flags** | Liga uma funcionalidade para uma porcentagem, um grupo ou uma pessoa; desliga na hora se der problema | 1 milhão de consultas |
| **Experiments** | Teste A/B em cima de uma flag: sorteia as pessoas, mede a métrica (evento, funil ou tabela) e faz a estatística | junto com as flags |
| **Surveys** | Pesquisa NPS, CSAT, múltipla escolha ou texto livre dentro do produto, para quem você escolher | 1.500 respostas |
| **Error tracking** | Junta os erros do front, do back e do app, com a gravação da sessão; liga o erro ao GitHub | 100 mil erros |
| **Data warehouse** | Traz dados de fora (Stripe, Postgres, Supabase, HubSpot, anúncios…) para cruzar com os eventos numa consulta SQL | 1 milhão de linhas |
| **Data pipelines** | Manda eventos em tempo real para Slack, webhook, CRM; exporta para um banco | 10 mil disparos |
| **AI Observability** | Registra cada chamada de LLM do produto: prompt, resposta, custo, tempo, avaliações | 100 mil eventos |
| **PostHog AI** | Um analista dentro do PostHog que responde em linguagem natural, cria gráficos e escreve SQL | 500 créditos |

Também tem logs, e-mails (workflows) e Revenue analytics. A página do Revenue analytics não abriu,
então ele não está confirmado.

**Preço:** o plano grátis não pede cartão (1 projeto, 1 ano de histórico). O pago custa US$ 0 de
base: você paga só o que passar da cota, sem custo por pessoa, com limite de gasto por produto.
Startups podem ganhar US$ 50 mil em créditos por 12 meses.

**Onde os dados ficam:** nuvem nos EUA ou na UE, escolhida no cadastro. Também dá para hospedar por
conta própria com Docker (4 vCPU e 16 GB de RAM), mas sem suporte, e as funções pagas não vêm.

**SDKs:** JavaScript, Next.js, React, React Native, iOS, Android, Flutter, Node, Python e outros.
No site, o SDK já captura sozinho as visitas, os cliques e os formulários enviados (sem os valores
digitados).

## O servidor MCP

É o que deixa um bot consultar o PostHog.

- Endereço `https://mcp.posthog.com/mcp`, por HTTP. Conectar é grátis.
- Login por OAuth, ou por uma chave pessoal com o modelo "MCP Server", que só vê um projeto.
- **Somente leitura:** com o cabeçalho `x-posthog-read-only: true`, somem todas as ferramentas que
  criam, mudam ou apagam.
- **Só o necessário:** `features=` e `tools=` limitam as ferramentas, por exemplo só funis e SQL.
- Cobre todos os produtos acima: funis, retenção, SQL, gravações, flags, experimentos, pesquisas,
  erros.
- A própria documentação alerta para injeção de prompt: um dado do produto pode trazer texto
  malicioso, então o bot trata tudo como dado.

## Onde entra na cozinha

### Time de startup: o funil sai de dado real

Hoje o Growth lê dois CSVs inventados (`metricas-mensais.csv` e `growth/campanhas.csv`). Com o
PostHog ligado a um produto de verdade:

| Quem | Usa | Para |
|---|---|---|
| Growth | Product e Marketing analytics | Funil da semana, CAC por campanha e conversão até pagante sem planilha; o `utm_campaign` liga o anúncio ao pagante |
| Growth, Chefe | Experiments e Feature flags | A skill `testes-ab` vira execução: a variante entra por flag e a estatística sai pronta |
| Produto, Atendimento | Session replay e Surveys | Ver onde a pessoa trava na ativação; perguntar por que ela cancelou (skill `pesquisa-de-cliente`) |
| Financeiro | Data warehouse com o Stripe | Receita, churn e LTV no mesmo lugar que o funil |
| Marketing | Web analytics | Qual página e qual promessa convertem |
| Jurídico | — | Revisar a gravação de sessão e os cookies perante a LGPD (o que mascarar, o aviso de consentimento) |

No canal Melhorias, o "pronto quando" e a métrica de negócio de cada feature viram um gráfico ou uma
flag no PostHog, e o Chefe e o Growth leem o resultado nele.

### Brigada de código: o produto já nasce medido

- **Instrumentação:** o Dev instala o SDK e cria os eventos do funil (cadastro, ativação, pagamento)
  com um padrão de nomes. Isso caberia numa skill de domínio `posthog`, pelo caminho de sempre
  (issue, aprovação e eval).
- **Lançamento por flag:** a feature entra na `main` desligada e liga aos poucos. Se der problema,
  desliga sem voltar o código.
- **Erros:** o error tracking vira entrada de bug para a brigada, com a gravação da sessão junto.
- **Prova de entrega:** na prévia, o evento novo aparece no console; depois da promoção, o Fábio
  confere no PostHog que ele chegou em produção.

### O que não muda

A empresa do time de startup é fictícia, sem produto rodando, então o teste continua com os CSVs. O
PostHog só faz sentido num produto de verdade, por exemplo um dos MVPs na Vercel.

## O que já está pronto

- Skill de domínio [`posthog`](../../dominios/posthog/SKILL.md): como instrumentar e provar.
- Quem lê o quê no time de startup: `times/startup/README.md`, seção "Dados do produto".
- Brigada: a Iris procura o erro e a gravação ao reproduzir um bug; o Fábio escolhe a skill no
  plano e confere o evento depois da promoção; o Dev instrumenta sem acessar o PostHog.
- Campo `analytics` no `modelos/cozinha.yaml` e "Dados do produto" no briefing.
- Como ligar e quem controla o acesso: `perguntas-e-respostas.md`, seção OpenBot.
