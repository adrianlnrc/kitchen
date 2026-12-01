---
name: desenho
description: Cria um desenho ou diagrama no Excalidraw (.excalidraw) a partir de uma especificação JSON, com setas presas às caixas e conferência de layout. Use sempre que o usuário pedir um desenho, diagrama, fluxograma, esquema, mapa de arquitetura ou "desenha isso", ou quiser corrigir um desenho .excalidraw que esta skill gerou.
---

# desenho

O script faz o trabalho mecânico (posição das setas, texto centrado, ids, conferência de sobreposição).
Você decide **o que** desenhar e **onde**, numa especificação JSON. Formato completo em
[FORMATO.md](FORMATO.md).

## 1. Entenda o que o desenho precisa mostrar

Antes de posicionar qualquer caixa, escreva em uma frase a pergunta que o desenho responde
("como uma issue vira merge?"). Separe em partes (quadros) quando houver mais de uma pergunta.
Se o pedido for vago, pergunte o que deve aparecer.

## 2. Escreva a especificação

Salve como `<nome>.desenho.json` **ao lado** do `.excalidraw` final. A especificação é a fonte: toda
correção futura é feita nela, nunca editando o `.excalidraw` à mão. Siga as convenções de cor do
FORMATO.md. Toda seta liga duas caixas (`de` → `para`); para uma seta que volta ou contorna, use `via`.

## 3. Gere e corrija até não haver avisos

```bash
python3 <esta skill>/scripts/desenho.py <nome>.desenho.json <nome>.excalidraw
```

Código 2 = gerou com `AVISO:`. Corrija a especificação e gere de novo até sair com código 0.
Nunca entregue com aviso. O script barra:

- texto que não cabe na caixa;
- caixas que se sobrepõem;
- **rótulo a menos de 12 px de uma caixa ou de qualquer seta**, inclusive a própria (a regra existe
  porque rótulos colados em seta e em borda de caixa ficaram ilegíveis). Para corrigir, afaste as
  caixas (deixe pelo menos 80 px entre caixas ligadas por seta com rótulo) ou use `rotulo_em`.

O texto solto já sai com sobra de largura para a última letra não ser cortada.

## 4. Olhe o resultado

```bash
<esta skill>/scripts/previa.sh <nome>.excalidraw      # imprime a URL local
```

Abra a URL num navegador que você controla (o navegador do app, se houver), espere o título da aba
virar `pronto` e tire um print. Procure o que o script não pega: seta cruzando caixa, leitura
confusa, quadro apertado. Corrija na especificação e repita. Pare a prévia com
`previa.sh --parar`.

**Pronto quando:** o script sai com código 0 e o print não mostra seta cruzando caixa nem texto cortado.

## 5. Exporte quando o desenho for para um README ou página

O GitHub não mostra `.excalidraw`. Com a prévia rodando, abra a URL com `?exportar=1` e espere o
título virar `exportado`: o script grava `<nome>.png` (escala 2) e `<nome>.svg` ao lado do
`.excalidraw`. No README, use o PNG e linke o `.excalidraw` para edição:

```markdown
[![<descrição>](docs/<nome>.png)](docs/<nome>.excalidraw)
```

Exporte de novo sempre que regerar o desenho.

## 6. Entregue

Diga o caminho do `.excalidraw` e como abrir: arrastar para o excalidraw.com, ou **Abrir** no menu.
Mencione que a especificação `.desenho.json` é o arquivo a editar para mudanças.
