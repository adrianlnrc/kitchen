# Contexto de produto da Comandinha

> **Fictício.** Empresa, concorrentes, personas e citações inventados para testar o time de startup.
> Modelo: skill `contexto-de-produto` (`/data/kitchen/dominios/marketing/contexto-de-produto/`).

**Versão:** v1 (2026-12-03)

## Produto

- **Uma frase:** estoque e pedidos de restaurante pequeno pelo celular, a partir da foto da nota.
- **O que faz:** o dono fotografa a nota do fornecedor, o app atualiza o estoque e avisa o que está
  acabando; no Pro, o pedido sai pelo WhatsApp do fornecedor.
- **Categoria** (como o cliente procura): "controle de estoque para restaurante".
- **Modelo:** SaaS mensal, Básico R$ 109 e Pro R$ 189, trial de 14 dias sem cartão.

## ICP

Restaurantes independentes de 1 a 3 unidades, com 5 a 30 funcionários, que compram de 5 ou mais
fornecedores por semana e hoje controlam o estoque em caderno, planilha ou de cabeça. Quem decide é o
dono; quem usa todo dia pode ser o dono ou o encarregado da cozinha.

**Trabalhos:** não deixar faltar ingrediente no meio do serviço; parar de jogar comida fora; gastar
menos tempo fazendo pedido.

## Personas

| Persona | O que importa | Desafio | Valor prometido | Fonte e confiança |
|---|---|---|---|---|
| Dono que faz tudo (1 unidade) | Tempo e dinheiro no fim do mês | Faz o estoque à noite, cansado, e esquece | Estoque atualizado sem digitar | tickets e feedback; média |
| Encarregado da cozinha | Não ser culpado quando falta algo | Depende do dono para pedir | Alerta do que acaba e pedido em um toque | feedback do Pro; baixa |
| Dono de 2–3 unidades | Ver as unidades juntas, cortar desperdício | Cada unidade controla de um jeito | Relatório de desperdício por unidade | feedback ("mais de 3 unidades"); baixa |

## Dores

- **Problema:** descobrir que acabou o ingrediente na hora do serviço; comprar demais e jogar fora.
- **Por que as alternativas falham:** caderno e planilha dependem de alguém digitar todo dia; o
  sistema do PDV é caro e complicado para quem tem uma unidade.
- **Custo:** horas por semana com pedido e contagem; perda estimada pelo cliente em 5–10% das compras.

## Concorrência

- **Direto:** "EstoqueFácil" (fictício), app de estoque genérico, R$ 79/mês, sem leitura de nota.
- **Secundário:** módulo de estoque do sistema de PDV, incluso em planos a partir de R$ 250/mês.
- **Indireto:** caderno, planilha, o fornecedor que "já sabe" o que mandar.

## Diferencial

A foto da nota substitui a digitação; o alerta chega antes de faltar. Ninguém no segmento faz a
leitura da nota (observado nos sites dos concorrentes em nov/2026, fictício).

## Objeções e anti-persona

| Objeção | Resposta |
|---|---|
| "Não tenho tempo para mais um app" | Uma foto por nota; o resto é automático |
| "Minha nota é escrita à mão" | Hoje só lê nota impressa: leitura manuscrita está no roadmap (beta fev/2027) |
| "Ficou caro depois do reajuste" | Relatório de desperdício paga a assinatura; plano anual em estudo |

**Anti-persona:** rede com mais de 3 unidades e sistema de PDV integrado (precisa de integração que
ainda não existe e cancela).

## Troca de solução

- **Empurra:** faltou ingrediente num sábado cheio; fim de mês com perda alta.
- **Atrai:** foto da nota no anúncio; trial sem cartão.
- **Hábito:** o caderno "funciona" e todo mundo conhece.
- **Medo:** perder tempo configurando; a nota não ser lida.

## Linguagem do cliente

- "Eu descubro que acabou o queijo quando o pedido já entrou."
- "Jogo fora meia geladeira por semana."
- "Minha nota é na mão, o app não leu."
- **Use:** foto da nota, não faltar, desperdício. **Evite:** ERP, gestão integrada, inventário.

## Provas

1.134 clientes; indicação traz ~69 clientes novos por mês (nov/2026).

## Metas

Do `briefing.md`: churn abaixo de 4,5%, CAC dos anúncios abaixo de R$ 200, plano anual. Conversão
principal: trial que ativa (primeira nota fotografada e primeiro alerta em 7 dias).

## Aprendizados

O time propõe; o Adrian aprova em cartão; o aprovado entra em
`/data/OpenBot/Shared/startup/aprendizados.md` (este arquivo só muda por PR).

| Data | Aprendizado | Evidência | Vale para | Situação |
|---|---|---|---|---|
| 2026-11 | A promessa "foto da nota" traz o CAC mais baixo dos anúncios | `growth/campanhas.csv`: R$ 187 (out) e R$ 230 (nov) contra R$ 307–667 dos outros | anúncios, landing | ativo |
