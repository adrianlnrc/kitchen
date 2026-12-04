# Mapa de funil (MindMeister)

O padrão de todo mapa de funil que o time desenha no MindMeister. Um formato só deixa qualquer mapa
legível de relance e deixa o script conferir e desenhar.

## Os seis níveis

| Nível | O que é | Exemplo |
|---|---|---|
| 1 | Origem: `Inbound` (o cliente vem até você) ou `Outbound` (você vai até ele) | Inbound |
| 2 | Canal de aquisição: de onde vêm os clientes | Instagram, LinkedIn, X, Ads, Blog, YouTube, Landing page |
| 3 | Foco do funil naquele canal, em uma frase: `Foco: …` | Foco: mostrar a fidelidade em uso no balcão |
| 4 | Etapa: `Topo de funil`, `Meio de funil`, `Fundo de funil` | Topo de funil |
| 5 | Conteúdo, com um objetivo cada: `Conteúdo <tipo> com foco em <objetivo>` | Conteúdo educativo com foco em atrair quem perde cliente |
| 6 | Exemplo concreto da peça: `Ex: …` | Ex: Reels mostrando o carrinho do produto |

Funil de vendas PLG (o produto conduz a venda) usa as etapas `Landing page`, `Cadastro`, `Ativação`,
`Checkout`, `Pagamento` e `Expansão` no nível 4, no lugar de topo, meio e fundo.

## Para o mapa respirar

- Nó curto: canal até 30 caracteres, foco e conteúdo até 90, exemplo até 110. O script quebra as
  linhas em 32 caracteres.
- Dois conteúdos por etapa, um exemplo por conteúdo. Mais que isso vira outro mapa.
- Um mapa por produto e público. Versão nova é edição do mesmo mapa, não mapa novo.

## Como desenhar

1. Escreva o rascunho como lista, 2 espaços por nível, com o título na primeira linha
   (`# <TIPO> · Funil <produto> (<público>)`), e grave em
   `/data/OpenBot/Shared/startup/marketing/funis/<AAAA-MM-DD>-<nome>.md`.
2. Confira: `/data/kitchen/cli/mapa-de-funil <rascunho>`. Corrija até sair `ok`.
3. Mapa novo: `mm_maps_create` com o título (revisão 1). Mapa existente: `mm_maps_get` para ler a
   revisão.
4. Gere a chamada: `/data/kitchen/cli/mapa-de-funil <rascunho> --map-id <id> --revision <n>` e passe o
   JSON inteiro numa única `mm_changes_apply`. Mapa existente: acrescente `--manter-titulo` e, antes,
   remova numa chamada os ramos que o rascunho substitui.
5. Leia o mapa de volta (`mm_maps_get`) e confira o número de nós.
6. Acrescente uma linha ao índice `/data/OpenBot/Shared/startup/marketing/funis.md`: data, nome,
   link, objetivo, quem criou.

```
# TESTE · Funil Fidelize (B2B)
- Inbound
  - Instagram
    - Foco: mostrar a fidelidade em uso no balcão
      - Topo de funil
        - Conteúdo educativo com foco em atrair quem perde cliente
          - Ex: Reels mostrando o cliente que não volta
        - Conteúdo de bastidor com foco em mostrar a dor do cartão de papel
          - Ex: Carrossel com o cartão de papel perdido na carteira
```
