# Métricas de confiança

O pstack mede confiança por **evidência por decisão** (log `show-me-your-work`, tabela regra → o que a
garante, bloqueio só com falha reproduzida). Esta pasta acrescenta **números**, calculados a partir
dessa evidência e do GitHub, para decidir quando subir um degrau na escada de confiança.

## Registro

[`registro.tsv`](registro.tsv): uma linha por PR entregue pela cozinha, escrita pelo Dev no merge.
Valores numa linha só, separados por tab. Evidência é ponteiro (link, caminho), nunca texto longo.

| Coluna | Conteúdo |
|---|---|
| `data` | ISO 8601 do merge |
| `projeto` | repositório |
| `pr` | link do PR |
| `risco` | `normal` ou `alto` |
| `verificador` | `nao`, ou `aprovado`/`reprovado` com o nº de rodadas (`aprovado-2`) |
| `amostrado` | `nao`, `ok` (você provou e concordou) ou `discordou` |
| `escape` | link da issue de um bug que passou pela verificação (preenchido depois), ou vazio |
| `intervencoes` | nº de vezes que uma pessoa precisou corrigir o rumo durante a tarefa |
| `turnos` | turnos do agente na tarefa |
| `custo_usd` | custo estimado da tarefa |
| `regras_novas` | lint rules / scripts / skills criados por causa desta tarefa (links) |
| `evidencia` | link do relatório de verificação |

## Métricas

| Métrica | Conta | Para que serve |
|---|---|---|
| Verificação correta | PRs amostrados `ok` ÷ PRs amostrados | Você concorda com o veredito da cozinha? |
| Escapes | PRs com `escape` preenchido ÷ PRs | A verificação deixa bug passar? |
| Regras e reincidência | regras novas por semana; erro que voltou depois de virar regra | O ambiente está aprendendo? |
| Custo e turnos | média por PR, com e sem Verificador | Quanto custa a confiança? |
| Intervenções humanas | média por PR | A cozinha anda sozinha? |

## Escada de confiança

Critério inicial para dar mais autonomia num tipo de mudança: **≥ 20 PRs amostrados, 0 escapes e
verificação correta ≥ 95 %** naquele tipo. Ajuste o critério quando houver dados; registre a mudança
em `docs/decisoes.md`.

O cálculo automático (`cli/metricas`) entra quando houver pelo menos 10 linhas no registro.
