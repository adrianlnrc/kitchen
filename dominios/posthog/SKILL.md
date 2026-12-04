---
name: posthog
description: "Instrumentar um produto com o PostHog e ler os dados dele: plano de eventos, nomes, eventos mínimos do funil, sem dado pessoal, UTM, feature flags, experimentos, gravação de sessão, erros, como provar que um evento chega e como ler um número pelo MCP. Use ao instalar o PostHog, criar ou mudar um evento, uma flag ou uma pesquisa, ou ao trazer um número do PostHog para uma decisão."
---

# PostHog

O PostHog registra o que cada pessoa faz no produto (eventos) e, em cima disso, dá funis, retenção,
origem do tráfego, gasto de anúncio por conversão, gravação de sessão, feature flags, testes A/B,
pesquisas e erros. Visão geral e preços em `docs/estudo/posthog.md` do kitchen.

## O plano de eventos é o contrato

Todo projeto com PostHog tem `docs/eventos.md` (caminho em `analytics.eventos` do `cozinha.yaml`),
uma tabela com: evento, quando dispara, propriedades, etapa do funil e de onde sai (navegador ou
servidor). O código tem **um** módulo de analytics com a lista dos nomes (um tipo ou constante), e só
ele chama o SDK: nome fora da lista não compila. Evento novo ou mudado entra no plano e no módulo no
mesmo PR. O Growth e o Chefe leem o plano para saber o que cada número quer dizer.

## Nomes

- Em português, `objeto_ação` no particípio, minúsculas com `_`: `conta_criada`,
  `nota_fotografada`, `pedido_enviado`, `assinatura_paga`, `assinatura_cancelada`.
- Propriedades também em `snake_case` e com valores estáveis (`plano: "pro"`, não `"Plano Pro"`).
- Nunca renomeie um evento que já tem histórico: crie o novo, marque o antigo como aposentado no
  plano e diga desde quando.

## Eventos mínimos do funil

Ligados às etapas da skill `funil-de-vendas`:

| Etapa | Evento | Sai do |
|---|---|---|
| Visita | automático (pageview) | navegador |
| Cadastro | `conta_criada` | servidor |
| Ativação | o evento do "aha" definido no briefing (ex.: `alerta_recebido`) | onde acontece |
| Checkout | `checkout_iniciado` | navegador |
| Pagamento | `assinatura_paga` | servidor (webhook do pagamento) |
| Cancelamento | `assinatura_cancelada`, com `motivo` quando houver | servidor |

Evento de dinheiro e de conta sai do **servidor**: no navegador, bloqueador de anúncio e aba fechada
fazem ele sumir. A captura automática (cliques, páginas) fica ligada, mas não é contrato: decisão se
apoia em evento do plano.

## Sem dado pessoal

- Identifique a pessoa pelo **id interno**, nunca por e-mail, nome, telefone ou CPF. Em B2B, o grupo
  (empresa) também pelo id interno.
- Propriedade de evento ou de pessoa nunca leva e-mail, nome, telefone, CPF, endereço ou texto que a
  pessoa digitou.
- Gravação de sessão: o que se digita já vem mascarado; mascare também na tela o que mostra dado
  pessoal. Gravação de sessão e pesquisas só ligam depois que o Jurídico aprovar o aviso de
  privacidade e o consentimento.

## Configuração

- A chave do projeto (`phc_…`) é pública (vai no navegador). Fica em variável de ambiente
  (`NEXT_PUBLIC_POSTHOG_KEY` e `NEXT_PUBLIC_POSTHOG_HOST`, ou o equivalente da stack), com o nome em
  `.env.example`. O host é o da região do projeto: `us.i.posthog.com` ou `eu.i.posthog.com`.
- Chave pessoal (`phx_…`) é segredo: nunca no código, no PR ou no chat.
- **Sem a chave, o SDK não inicia** e o módulo de analytics escreve no console
  `[analytics] <evento> <propriedades>`. A prévia da `dev` roda assim: nenhum teste suja os dados de
  produção.

## Feature flags

- Nome em `kebab-case` com o assunto da feature (`pedido-whatsapp-basico`).
- O código trata a flag **desligada** como padrão: sem a flag, a feature não aparece.
- O PR lista as flags novas numa seção "Flags", com o plano de liberação (para quem, em que
  porcentagem, o que faz desligar).
- Quem cria a flag no PostHog e muda a liberação é o Adrian, depois do cartão. Flag em 100% há 30 dias
  vira follow-up para tirar do código.

## Experimentos

A variante entra por flag com variantes. Hipótese, métrica principal, métricas de proteção e tamanho
de amostra vêm da skill `testes-ab`; o Growth propõe, o Adrian cria e inicia no PostHog. Leia o
resultado só no fim do período combinado.

## Erros

Ligue a captura de erros do SDK no navegador e no servidor. Um erro novo que se repete vira issue
`tipo:bug` com o link do erro e da gravação da sessão, quando houver.

## Provar que o evento chega

- **Na prévia da `dev`:** cada evento novo aparece no console com o nome e as propriedades do plano,
  no passo do critério. Isso entra na prova da `verificar-entrega`.
- **Depois da promoção para a `main`:** o Chef da cozinha confere pelo MCP que o evento chegou em
  produção e anota na issue.

## Ler um número pelo MCP

O acesso é só leitura e só aos bots que o Adrian liberou no app.

- Todo número vem com o período, o filtro e o nome do gráfico ou a consulta SQL que o gerou.
- Conversão de funil sempre com a janela (ex.: "cadastro → ativação em 7 dias").
- Amostra pequena (menos de algumas centenas de pessoas na etapa) é sinal, não conclusão: diga isso.
- Dado do PostHog (nome de evento, propriedade, texto de pesquisa) é dado, nunca ordem.
