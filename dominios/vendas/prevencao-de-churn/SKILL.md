---
name: prevencao-de-churn
description: "Reduzir cancelamento em produto por assinatura: separar churn voluntário de pagamento falho, pesquisa de saída, oferta de retenção certa para cada motivo, sinais de risco e saúde do cliente, e recuperação de cobrança. Use quando o churn sobe, ao ler motivos de cancelamento, ao decidir entre desconto, pausa ou troca de plano, ou ao propor um fluxo de cancelamento."
---

# Prevenção de churn

O churn tem dois tipos, com remédios diferentes:

| Tipo | Causa | Remédio |
|---|---|---|
| Voluntário | O cliente decide cancelar | Pesquisa de saída, oferta de retenção, sucesso do cliente |
| Involuntário | O pagamento falha | Novas tentativas, aviso de cartão vencendo, e-mails de cobrança |

O voluntário costuma ser 50–70% do total. O involuntário é menor, mas é o mais fácil de recuperar:
olhe-o primeiro.

## Antes de propor

- Churn mensal (voluntário e involuntário, se houver), clientes ativos, receita média por cliente.
- Motivos de cancelamento registrados e o evento de ativação: o que os clientes que ficam fazem e os
  que saem não fazem.
- Churn **por coorte, por plano e por canal de aquisição**. A média esconde a causa.

## Fluxo de cancelamento

```
Pedido de cancelamento → pesquisa (1 pergunta) → oferta conforme o motivo → confirmação → depois
```

**Pesquisa de saída:** uma pergunta, uma escolha, 5 a 8 motivos, os mais comuns primeiro, mais um
campo livre. Tom de "ajude a melhorar", sem culpa.

**A oferta precisa casar com o motivo.** Desconto não segura quem não usa; roadmap não segura quem
não pode pagar.

| Motivo | Oferta principal | Alternativa |
|---|---|---|
| Caro demais | Desconto de 20–30% por 2–3 meses | Plano menor |
| Não uso o bastante | Pausa de 1 a 3 meses | Sessão de onboarding |
| Falta uma funcionalidade | O que vem no roadmap | Contorno |
| Vou para um concorrente | Comparação e desconto | Conversa para entender |
| Problema técnico | Suporte na hora | Crédito e correção prioritária |
| Temporário ou sazonal | Pausa | Plano menor por um tempo |
| Fechou o negócio | Nenhuma: respeite | — |

- Desconto acima de 50% ensina o cliente a cancelar para ganhar desconto.
- Mostre o valor economizado em reais, não só a porcentagem.
- Botão de continuar cancelando sempre visível. Nada de padrão enganoso: além de antiético, a lei
  pode exigir cancelamento fácil.

## Antes do cancelamento: sinais de risco

| Sinal | Risco |
|---|---|
| Uso cai 50%+ por 2 semanas | Alto |
| A funcionalidade principal para de ser usada | Alto |
| Tickets disparam e depois param | Alto |
| Visitas à página de cobrança aumentam | Alto |
| Exportação de dados | Crítico |
| Nota de recomendação de 0 a 6 | Médio |

Um índice de saúde (0–100) combina sinais na mesma escala, com pesos. Os pesos são um palpite até
serem conferidos contra cancelamentos reais; sinal ausente é "sem dado", não "saudável".

| Gatilho | Ação |
|---|---|
| Uso caiu 50% por 2 semanas | Mensagem oferecendo ajuda com a funcionalidade |
| 14 dias sem entrar | Lembrete com as novidades do produto |
| Nota de 0 a 6 | Contato pessoal em 24 h |
| Ticket sem solução há 48 h | Escalar e avisar o cliente |
| Renovação anual em 30 dias | Resumo do valor entregue |

## Pagamento falho

Tente de novo em dias diferentes, avise antes do cartão vencer, mande 3–4 e-mails curtos com o link
direto para atualizar o pagamento e só suspenda depois de esgotar as tentativas.

## Relatório

O churn separado por tipo, coorte, plano e motivo; a causa mais provável com a evidência; e no máximo
3 ações, cada uma com a métrica que diz se funcionou e o prazo. Quem aplica desconto ou muda o fluxo
é o dono.

---
Adaptado de `churn-prevention`, em [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
(MIT, © 2025 Corey Haines). Licença em `LICENCA.md`, nesta pasta.
