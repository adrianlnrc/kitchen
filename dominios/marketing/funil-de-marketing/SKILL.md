---
name: funil-de-marketing
description: "Funil de marketing de uma startup ou SaaS: ICP, canais inbound e outbound, topo, meio e fundo de funil, conteúdo e criativo por etapa, experimentos e rastreamento. Use ao analisar campanhas, propor experimento de aquisição, escolher canal, escrever pauta ou briefing de criativo, ou ler os números de um funil de marketing."
---

# Marketing

O funil de marketing leva uma pessoa de "nunca ouvi falar" até "quero testar". Ele termina onde o
funil de vendas começa (cadastro, trial ou pedido de reunião): para essa parte, veja a skill
`funil-de-vendas`. Antes de tudo, leia o contexto de produto da empresa (skill `contexto-de-produto`).

## Antes de qualquer campanha: mercado, ICP e personas

1. **Mercado:** o que os concorrentes fazem, cobram e prometem (skill `benchmark-de-concorrentes`).
   Sem isso, não dá para saber se uma promessa diferencia ou só repete o mercado.
2. **ICP:** a empresa ou pessoa ideal, em 5 linhas (abaixo). Sem ele, todo número é ruído.
3. **Personas dentro do ICP:** quem decide, quem usa, quem paga. Um ICP como "empresas B2B de
   tecnologia que faturam acima de R$ 50 mil por mês e vendem online com checkout" tem várias
   personas (o fundador, o gerente de marketing, o financeiro), e cada uma pede uma mensagem e uma
   etapa de funil diferentes. Persona sai de dados, não de imaginação (skill `pesquisa-de-cliente`).

O ICP:

- **Quem:** segmento, porte, cargo de quem decide e de quem usa.
- **Dor:** o problema em palavras do cliente (tire de ticket, entrevista ou review, nunca invente).
- **Gatilho:** o que acontece na vida dele que faz procurar uma solução agora.
- **Onde está:** os canais que ele usa de verdade (Instagram, Google, LinkedIn, grupos, eventos).
- **Quem não é:** o perfil que compra e cancela logo. Cortar esse perfil baixa o CAC.

## Canais

- **Inbound:** o cliente vem até você. Conteúdo orgânico, SEO, YouTube, Instagram, landing page e
  anúncios pagos.
- **Outbound:** você vai até contatos escolhidos. Prospecção, e-mail frio, LinkedIn, ligação.

O que separa os dois é quem dá o primeiro passo, não se é pago. Compare os canais por **CAC e
conversão até pagante**, nunca por alcance ou cliques.

## Etapas e conteúdo

| Etapa | Objetivo | Conteúdo | Métrica que decide |
|---|---|---|---|
| Topo (awareness) | Atenção de quem tem a dor | Problema, tendência do nicho, bastidores | Alcance qualificado, custo por visita do ICP |
| Meio (consideração) | Mostrar que você resolve | Funcionalidade em uso, comparação, tutorial, case | Visita → cadastro |
| Fundo (conversão) | Fazer agir agora | Demonstração, prova social, oferta, garantia | Cadastro → pagante, CAC |

- Cada peça tem **uma** etapa e **um** objetivo. Uma peça que tenta servir às três não serve a
  nenhuma.
- Equilibre: só topo traz seguidor sem cliente; só fundo esgota o público.
- Em startup com pouco caixa, priorize o fundo e o meio, que se medem rápido. Marca de topo para
  público grande é aposta de longo prazo.
- O criativo vencedor de fundo de funil é o ativo mais valioso do marketing: descubra **qual
  promessa** ele faz e leve isso ao produto e às outras peças.

## Desenhar o funil (MindMeister)

Todo mapa de funil segue os seis níveis de [references/mapa-de-funil.md](references/mapa-de-funil.md):
Inbound/Outbound → canal → foco → topo, meio e fundo → conteúdo com um objetivo → exemplo. O
`cli/mapa-de-funil` do kitchen confere o rascunho e gera a chamada que desenha o mapa inteiro de uma vez.

## Experimento

Tudo é baseado em dados: antes de trocar uma landing page, meça quanto a atual converte e teste a
nova contra ela (skill `testes-ab`). Todo experimento tem, por escrito, antes de começar:

1. **Hipótese:** "se mudarmos X para o público Y, a métrica Z sobe, porque…".
2. **Uma variável** por vez (criativo, público, oferta ou página, não tudo junto).
3. **Métrica que decide** e o valor que conta como vitória.
4. **Duração e verba**, e o volume mínimo para decidir (sem volume, o resultado é sorte).
5. **Critério de parada:** o resultado que faz desligar antes do fim.

Ao relatar: o que ganhou, por quanto, com que volume e **qual promessa ou funcionalidade aparece no
vencedor**. É isso que vira pedido de produto.

## Rastreamento e atribuição

- UTM em todo link de campanha (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content` para o
  criativo).
- Eventos no produto com nomes estáveis: `cadastro`, `ativacao`, `pagamento`, `cancelamento`.
- Uma ferramenta de product analytics (PostHog, GA4, Mixpanel) ligando campanha → evento.
- Sem rastreamento numa etapa, diga isso no relatório em vez de estimar a conversão dela.
- **Uma fonte de verdade para a contagem** de conversões: o sistema onde o dinheiro é real
  (cobrança, banco de dados). Google, Meta e GA explicam de onde veio, mas não mudam quantas foram.
- **Nunca some o que cada plataforma diz:** todas reivindicam a mesma venda. A soma sempre passa do
  total real.
- **Pergunte "como você conheceu a gente?"** no cadastro, com opções e um campo livre. Isso pega o
  que o rastreamento não vê: indicação, grupos de WhatsApp, podcast.
- Muito tráfego "direto" ou de busca pela marca costuma ser topo de funil funcionando sem crédito.
  Confira antes de cortar o canal de topo.
- Compare por tendência entre as fontes (todas dizem que subiu?), não por número exato.

## Erros comuns

- Otimizar clique ou seguidor em vez de pagante que fica.
- Mudar várias coisas ao mesmo tempo e não saber o que funcionou.
- Declarar vitória com volume pequeno.
- Atribuir ao último clique o que veio de indicação ou de conteúdo antigo.
- Copiar o funil de outra empresa sem conferir se o ICP é o mesmo.
