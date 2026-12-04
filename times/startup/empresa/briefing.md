# Comandinha (empresa fictícia)

> **Fictícia.** Esta empresa, os clientes e os números foram inventados para testar o time de
> startup. Nada aqui é dado real.

## O produto

SaaS B2B para restaurantes pequenos (1 a 3 unidades) controlarem estoque e fazerem pedidos aos
fornecedores pelo celular. O dono fotografa a nota, o app atualiza o estoque e avisa o que está
acabando; o pedido sai por WhatsApp para o fornecedor.

## Planos

| Plano | Preço | O que tem |
|---|---|---|
| Básico | R$ 109/mês (era R$ 89 até ago/2026) | 1 unidade, estoque, lista de compras |
| Pro | R$ 189/mês | até 3 unidades, pedidos por WhatsApp, relatório de desperdício |

**Ativação:** o cliente fotografa a primeira nota e recebe o primeiro alerta de estoque em até 7
dias de trial. Pedido por WhatsApp é só do Pro.

Trial de 14 dias, sem cartão. Cobrança mensal no cartão ou boleto. Cancelamento a qualquer momento,
sem multa; não há reembolso proporcional (termos, seção 6).

## Números (detalhe em `metricas-mensais.csv` e `financeiro.csv`)

- 1.134 clientes ativos em nov/2026; MRR de R$ 150,8 mil.
- Lucro operacional desde jul/2026; caixa de R$ 616,8 mil.
- **Alerta:** depois do reajuste do Básico (set/2026), o churn foi de ~4% para 6,8% (out) e 7,1% (nov),
  e o CAC dos anúncios passou de R$ 151 para R$ 353.
- Indicação traz ~69 clientes novos por mês, sem custo direto.

- Campanhas de out–nov em `growth/campanhas.csv`: canal, promessa do criativo, trials, ativação e
  CAC de cada uma.

## Dados do produto

Nenhum: a empresa é fictícia e os números estão nos CSVs. Quando houver produto, aqui vão o
projeto do PostHog, a região (EUA ou UE), o evento de ativação e o caminho do plano de eventos.

## Repositório do produto

Nenhum: a empresa é fictícia. Para testar o caminho até a cozinha, o Adrian põe aqui um repositório
de teste com o topic `cozinha`, e o Chefe abre a issue nele.

## Time (pessoas fictícias)

- Fundador e CEO: o Adrian (no teste, faz o papel de dono e de cliente).
- 6 pessoas de engenharia e suporte humano de segunda linha (folha de R$ 61 mil).

## Metas do trimestre (dez/2026 a fev/2027)

1. Churn mensal de volta abaixo de 4,5%.
2. CAC dos anúncios abaixo de R$ 200.
3. Lançar o plano anual com desconto, se o financeiro e o jurídico aprovarem.

## Regras da empresa

- Dados de clientes seguem a LGPD: pedido de exclusão é atendido em até 15 dias.
- Nenhum bot manda mensagem a cliente real, publica anúncio, move dinheiro ou assina contrato: o
  time recomenda; o Adrian decide e executa.
