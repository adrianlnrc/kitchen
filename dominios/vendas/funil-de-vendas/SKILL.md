---
name: funil-de-vendas
description: "Funil de vendas e jornada do cliente de uma startup ou SaaS: PLG ou SLG, etapas do trial à compra, bow-tie (reconhecimento, educação, seleção, compromisso, ativação, impacto, expansão), onboarding, métricas de receita e como um achado do funil vira pedido de produto. Use ao analisar conversão, ativação, churn ou expansão, desenhar onboarding, qualificar leads, ou transformar dados de funil e campanha em melhoria de produto."
---

# Vendas

Vender não termina no pagamento: o cliente precisa ter resultado para renovar e comprar mais. O
funil de vendas começa onde o de marketing termina (skill `funil-de-marketing`) e continua depois
da compra. Para ativação, veja `onboarding-e-ativacao`; para churn, `prevencao-de-churn`; para preço,
`precificacao`.

## PLG ou SLG

Descubra qual é o modelo antes de analisar, porque muda quem mexe no funil.

| | PLG (Product-Led Growth) | SLG (Sales-Led Growth) |
|---|---|---|
| Quem conduz | O produto, self-service | Um time de vendas (SDR qualifica, vendedor fecha) |
| Serve para | Alto volume, ticket baixo, valor percebido no uso | Produto complexo, ticket alto, várias pessoas decidem |
| Alavanca principal | Onboarding, trial, paywall, convite, indicação | Cadência, roteiro, demonstração, proposta |
| Funil | anúncio/conteúdo → landing → cadastro/trial → **ativação** → checkout → pagamento | lead → MQL → SQL → reunião → proposta → fechamento |

Os dois se misturam (PLG com vendas para contas grandes, SLG com trial). Diga qual parte é qual.

Para desenhar um funil de vendas PLG no MindMeister, use o padrão de `funil-de-marketing/references/mapa-de-funil.md`
com as etapas Landing page, Cadastro, Ativação, Checkout, Pagamento e Expansão.

## Jornada completa (bow-tie)

| Antes da venda | Sinal de que passou |
|---|---|
| 1. Reconhecimento: percebe o problema e conhece a marca | visita, seguidor |
| 2. Educação: entende que você resolve | cadastro, pedido de demonstração |
| 3. Seleção: confia, tem as objeções respondidas, escolhe você | trial ativo, proposta aceita |
| 4. Compromisso: compra | primeiro pagamento |

| Depois da venda | Sinal de que passou |
|---|---|
| 5. Ativação (onboarding): primeiro resultado no produto | o evento de ativação definido para o produto |
| 6. Impacto: o resultado aparece no negócio do cliente | uso recorrente, número que o cliente reconhece |
| 7. Impacto recorrente: o resultado se repete | renovação, churn baixo na coorte |
| 8. Expansão: compra mais | upgrade, mais unidades, indicação |

- **Defina a ativação** de cada produto como um evento observável (por exemplo, "primeiro pedido
  enviado em até 3 dias"). Sem isso, não dá para medir o onboarding.
- Deixar o cliente ver o produto e decidir sem pressa aumenta a conversão. Trial sem cartão troca
  volume por qualidade: meça os dois.
- **Onboarding** o mais curto possível até a ativação. Cada passo a mais perde gente.
- Seleção é quebra de objeção: liste as objeções reais (tickets, cancelamentos, perguntas antes da
  compra) e onde cada uma é respondida (página, onboarding, FAQ, vendedor).

## Métricas

| Métrica | Conta | Alerta comum |
|---|---|---|
| Conversão por etapa | saída ÷ entrada de cada etapa | a etapa com a maior queda é onde agir primeiro |
| Taxa de ativação | ativados ÷ cadastros | abaixo de ~40% em PLG costuma indicar onboarding ruim |
| CAC | gasto de aquisição ÷ novos pagantes, **por canal** | CAC médio esconde canal ruim |
| Payback do CAC | CAC ÷ margem mensal por cliente | acima de 12 meses aperta o caixa |
| Churn | cancelamentos ÷ clientes no início do mês | olhe por coorte e por plano, não só o total |
| LTV | margem mensal por cliente ÷ churn mensal | LTV/CAC abaixo de 3 é crescimento caro |
| Receita de expansão (NRR) | receita da coorte hoje ÷ receita dela há 12 meses | acima de 100% a base cresce sozinha |

Os limites acima são referência de mercado para SaaS, não lei: diga que são referência.

## Do funil para o produto

No PLG, o produto edita o funil: uma mudança de produto é uma ação de vendas. Para transformar um
achado em pedido de produto:

1. **Ache a etapa:** onde está a maior queda ou o pior número (ativação, seleção, churn de coorte).
2. **Junte a evidência:** o número da etapa, o que o criativo vencedor promete, o que os tickets e
   os cancelamentos dizem. Duas fontes concordando valem mais que um número sozinho.
3. **Escreva o problema, não a solução:** "metade dos trials não envia o primeiro pedido" e não
   "fazer um tutorial".
4. **Proponha a mudança mínima** que mexe na etapa e diga a métrica que prova: "pronto quando a
   ativação passar de X% para Y% em 30 dias".
5. **Diga o que fica fora** e o risco (custo, jurídico, outra etapa que pode piorar).

O criativo que mais converte diz o que o cliente quer comprar. Se ele promete algo que o produto
entrega mal, o pedido de produto é fazer a promessa virar verdade no onboarding.

## Erros comuns

- Atacar o topo do funil quando o problema está na ativação ou no churn.
- Medir o churn só no total e não ver que é um plano ou uma coorte.
- Pedir uma feature porque um cliente grande pediu, sem olhar se ele é ICP.
- Confundir quem paga com quem usa: o onboarding é para quem usa.
