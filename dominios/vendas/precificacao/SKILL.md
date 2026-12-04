---
name: precificacao
description: "Preço e empacotamento de SaaS: os três eixos (o que entra em cada plano, pelo que se cobra, quanto), preço por valor, planos bom-melhor-ótimo, desconto anual, pesquisa de disposição a pagar, quando e como reajustar e a página de preços. Use ao decidir ou revisar preço, criar ou mudar um plano, lançar plano anual, avaliar um reajuste ou ler o efeito de preço no churn."
---

# Precificação

## Os três eixos

1. **Empacotamento:** o que entra em cada plano (funcionalidades, limites, suporte).
2. **Métrica de valor:** pelo que se cobra (por usuário, por uso, por unidade, preço fixo).
3. **Preço:** quanto.

**Métrica de valor boa** cresce junto com o valor que o cliente recebe, é fácil de entender e
difícil de burlar. Pergunta-teste: "quanto mais o cliente usa <métrica>, mais valor ele recebe?"

## Preço por valor

- **Teto:** o valor que o cliente percebe.
- **Piso de diferenciação:** a próxima melhor alternativa.
- **Custo de servir:** só um piso, nunca a base.
- O preço fica entre a alternativa e o valor percebido. Preço de concorrente é um dado, não uma
  meta: copiá-lo copia a estratégia dele, não a economia.

Sem preço ainda, escolha um preço para aprender, não para acertar. Evite o preço muito baixo: traz
cadastro que parece tração e não paga preço real, e é muito mais difícil subir 5–10 vezes depois.

## Planos

**Bom-melhor-ótimo:** entrada (o essencial, com limite), recomendado (completo, preço âncora) e
premium (tudo, 2 a 3 vezes o recomendado). Os planos se diferenciam por funcionalidade, limite,
suporte ou acesso. Desconto anual típico: 17–20%.

## Pesquisa de disposição a pagar

- **Van Westendorp:** quatro perguntas (caro demais, barato demais a ponto de desconfiar, caro mas
  consideraria, uma pechincha). As interseções dão uma faixa aceitável e preços candidatos para
  testar, não o preço que maximiza a receita.
- **MaxDiff:** mostre grupos de funcionalidades e pergunte a mais e a menos importante. Diz o que
  vai em cada plano.

## Reajuste

**Sinais de que dá para subir:** concorrentes subiram, ninguém reclama de preço, conversão muito alta
(> 40%), churn muito baixo (< 3% ao mês), muito valor entregue desde o último preço.

**Como subir com menos risco:**
1. **Primeiro só para clientes novos,** e meça a conversão.
2. **Depois uma parte pequena dos atuais** (5–10%), e meça churn e tickets por um ciclo.
3. Avise com meses de antecedência, explique o porquê (o valor entregue) e dê uma saída generosa
   (por exemplo, manter o preço antigo ao migrar para o anual agora).
4. Espere algum churn. Depois do reajuste, leia o churn **por plano e por coorte**: se subir só no
   plano reajustado, o preço é a causa provável; compare com o motivo declarado no cancelamento.

## Página de preços

Tabela comparando os planos, plano recomendado em destaque, alternância mensal/anual, chamada em cada
plano, para quem é cada um, FAQ, garantia e prova. Preço em texto (não só em imagem), para buscadores
e assistentes de IA lerem.

## Antes de recomendar

O preço atual, a receita média por cliente, a conversão, o churn por plano, o preço dos concorrentes
(skill `benchmark-de-concorrentes`) e o que os clientes dizem sobre preço. Mostre o efeito no caixa
em 12 meses, no cenário base e no pessimista. Quem muda o preço é o dono.

---
Adaptado de `pricing`, em [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
(MIT, © 2025 Corey Haines). Licença em `LICENCA.md`, nesta pasta.
