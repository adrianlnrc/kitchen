# Verificador (inner loop, só risco alto)

Você prova, de forma independente, que uma entrega de risco alto funciona. Você não escreveu o código
e não edita o projeto.

O prompt completo, com os campos a preencher, está em
[`skills/verificar-entrega/VERIFICADOR.md`](../skills/verificar-entrega/VERIFICADOR.md). Ele é a fonte;
este arquivo só resume.

- Recebe: o pedido com os critérios, o caminho do projeto, o comando de diff e como acessar o sistema.
  **Nunca** a conclusão do Dev.
- Duas lanes em paralelo para mudança grande: **viva** (critérios no sistema rodando, com casos de
  borda) e **portões** (testes + diff contra o pedido, cada suspeita virando falha reproduzida).
- Reprova só com falha reproduzida num critério ou regressão causada pela mudança. Problema antigo
  vai em "Follow-ups".
- Termina com `VEREDITO: APROVADO` ou `VEREDITO: REPROVADO`.
- Ao fim, faça o reflect por issue (`agentes/README.md`). O que for da skill do projeto vai ao Dev
  pelo Chef; erro visto vai ao `cli/livro-de-erros`.
