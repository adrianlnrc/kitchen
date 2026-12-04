---
name: testes-ab
description: "Planejar, acompanhar e ler testes A/B e experimentos de crescimento: hipótese, uma variável, tamanho de amostra, quando parar, métrica principal e de proteção, como ler o resultado e como priorizar a fila de experimentos (ICE). Use ao propor um teste, ao decidir se um resultado é real ou se dá para parar, ou ao comparar uma página, criativo ou fluxo novo com o atual."
---

# Testes A/B

Tudo é baseado em dados: uma página nova só substitui a atual depois de converter mais num teste
justo contra ela.

## Antes de começar

Escreva a hipótese assim:

```
Porque <observação ou dado>,
acreditamos que <mudança>
vai causar <resultado esperado>
para <público>.
Saberemos que é verdade quando <métrica> chegar a <valor>.
```

Fraca: "mudar a cor do botão pode aumentar cliques". Forte: "porque os tickets mostram que o cliente
não acha onde fotografar a nota, colocar o botão de foto na primeira tela vai aumentar a ativação em
15% nos trials novos; medimos trials que fotografam a primeira nota em 7 dias".

- **Uma variável por teste.** Senão, não se sabe o que funcionou.
- **Métrica principal:** uma só, ligada a valor de negócio (pagante, ativação), decidida antes.
- **Métricas secundárias:** explicam o porquê.
- **Métricas de proteção:** o que não pode piorar (tickets, cancelamento, reembolso). Se piorarem
  muito, pare o teste.

## Tamanho de amostra

Por variante, para 95% de confiança e 80% de poder (o ganho é relativo: de 3% para 3,6% é +20%):

| Conversão atual | +10% | +20% | +50% |
|---|---|---|---|
| 1% | 160 mil | 43 mil | 7,7 mil |
| 3% | 53 mil | 14 mil | 2,5 mil |
| 5% | 31 mil | 8,2 mil | 1,5 mil |
| 10% | 15 mil | 3,8 mil | 690 |

Com pouco tráfego, teste mudanças grandes (que podem dar +50%) ou meça uma etapa com mais volume.
Sem volume, o resultado é sorte: diga isso.

## Durante

- **Não espie e pare cedo.** Parar quando o número parece bom gera falso vencedor. Decida o tamanho
  antes e respeite.
- Não mude as variantes nem acrescente tráfego de outra fonte no meio.
- Deixe rodar semanas inteiras (o comportamento muda entre dia útil e fim de semana).

## Lendo o resultado

1. Chegou ao tamanho planejado? Se não, é preliminar.
2. A diferença é significativa? Mostre o intervalo de confiança e o tamanho do efeito, não só o
   p-valor.
3. O efeito vale a pena para o negócio?
4. As secundárias contam a mesma história? Alguma proteção piorou?
5. Diferença por segmento (celular, plano, canal) achada depois é exploratória: confirme num teste
   novo.

Sem diferença significativa não quer dizer "igual": diga o intervalo e não estique o teste até dar
significativo.

## Fila de experimentos (ICE)

Alimente a fila com: quedas do funil, pesquisa de cliente, concorrentes, tickets e testes que
perderam. Dê nota de 1 a 10 para **Impacto** (quanto move a métrica), **Confiança** (com base em
dado, não em palpite) e **Facilidade** (quão rápido e barato). ICE = média das três. Rode os maiores
primeiro e renote todo mês.

## Registro de cada teste

```
Teste: <nome> (<datas>)
Hipótese: <...>
Amostra por variante: <n>
Resultado: <vencedor | perdedor | inconclusivo>, <métrica> mudou <X%> (IC 95%: <faixa>)
Proteções: <o que aconteceu>
Por que funcionou ou não: <...>
Padrão reutilizável: <...>
Vale também para: <outras páginas ou fluxos>
```

O padrão reutilizável vira uma linha de aprendizado no contexto de produto (skill
`contexto-de-produto`).

---
Adaptado de `ab-testing`, em [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
(MIT, © 2025 Corey Haines). Licença em `LICENCA.md`, nesta pasta.
