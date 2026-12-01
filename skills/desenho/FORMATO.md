# Formato da especificação (`*.desenho.json`)

Coordenadas em pixels; `x` cresce para a direita e `y` para baixo. Todas as chaves são opcionais,
exceto as marcadas.

```json
{
  "titulo": "Título grande no topo",
  "subtitulo": "Uma linha de contexto",
  "quadros": [
    { "titulo": "1 · Fluxo", "x": 20, "y": 0, "w": 1200, "h": 400 }
  ],
  "caixas": [
    { "id": "issue", "texto": "GitHub Issues\n(outer loop)", "x": 50, "y": 90, "w": 180, "h": 90,
      "cor": "azul", "fonte": 18, "tracejada": false }
  ],
  "textos": [
    { "texto": "nota solta", "x": 60, "y": 300, "tamanho": 14, "cor": "cinza" }
  ],
  "setas": [
    { "de": "issue", "para": "triagem", "rotulo": "a cada 1 h",
      "lado_de": "direita", "lado_para": "esquerda",
      "via": [[300, 135]], "tracejada": false, "cor": "preto",
      "desloca_de": 0, "desloca_para": 0, "rotulo_em": [260, 100] }
  ]
}
```

| Chave | Obrigatória | Significado |
|---|---|---|
| `caixas[].id`, `x`, `y`, `w`, `h` | sim | Retângulo. O texto é centrado e preso a ele. |
| `caixas[].cor` | | `azul` `verde` `amarelo` `vermelho` `roxo` `laranja` `cinza` `branco` `transparente` ou `#hex`. |
| `setas[].de`, `para` | sim | Ids de caixas. A seta é **presa** às duas caixas: nunca sai do nada. |
| `setas[].lado_de`, `lado_para` | | `direita` `esquerda` `cima` `baixo`. Sem eles, o script escolhe pelo centro das caixas. |
| `setas[].via` | | Pontos intermediários `[x, y]` para contornar caixas (cotovelos). |
| `setas[].desloca_de`, `desloca_para` | | Desliza a ponta ao longo do lado, para separar setas que saem do mesmo lado. |
| `setas[].rotulo_em` | | Posição manual do rótulo, quando o automático encosta em algo. |
| `setas[].cor` | | `preto` `vermelho` `azul` `verde` `cinza` `roxo` ou `#hex`. |

## Convenções de cor

| Cor | Uso |
|---|---|
| azul | sistemas externos, entradas e saídas (GitHub, main) |
| amarelo | agentes e quem executa |
| verde | verificação e o que gera confiança |
| vermelho | decisão humana, falha |
| roxo | regra ou política |
| cinza | infraestrutura, filas, gatilhos |

## Dicas de layout

- Deixe pelo menos 80 px entre caixas ligadas por seta com rótulo; o rótulo fica no meio do trecho
  mais longo e precisa de 12 px de folga de qualquer caixa ou seta (o script avisa).
- Fluxo principal da esquerda para a direita; retorno ou correção em seta tracejada vermelha por fora.
- Quadros (`quadros`) agrupam partes do desenho; as caixas ficam dentro deles.
