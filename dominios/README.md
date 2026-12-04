# Biblioteca de domínio

Uma pasta por área de conhecimento (Qlik, Supabase, LGPD…). Um domínio tem uma skill (`SKILL.md`
na pasta) ou várias (uma subpasta com `SKILL.md` para cada). Eles **não** são globais: um projeto
declara os que usa no `cozinha.yaml` e `cli/sincronizar-dominios <projeto>` copia só essas skills
para `<projeto>/.claude/skills/`.

## Duas fontes

| Fonte | Onde | Para quê |
|---|---|---|
| Pública | esta pasta, `kitchen/dominios/` | domínios genéricos, que podem ser mostrados |
| Privada | repositório `kitchen-dominios`, clonado ao lado do `kitchen` | domínios com padrão de trabalho próprio: `qlik`, `tarea` |

O mesmo nome nas duas fontes é erro. Nenhuma das duas guarda dado de cliente.

## Diferença entre cozinha e domínio

| | Skill da cozinha (`skills/`) | Skill de domínio (`dominios/`) |
|---|---|---|
| Responde | *Como* trabalhar | *O que saber* sobre uma área |
| Exemplo | verificar-entrega, desenho | projeto-qlik-cloud, supabase |
| Onde fica ativa | Em toda sessão, em toda máquina | Só nos projetos que a declaram |

## Como uma skill nova entra aqui

1. O `reflect` (pstack) ou o Chef identifica a lacuna e abre uma issue neste repositório:
   `criar skill de domínio: <área>`, com a evidência.
2. O Adrian aprova.
3. O Dev escreve com o playbook `authoring-a-skill` do `poteto-mode`. Trabalho mecânico vai para um
   script dentro da skill.
4. O playbook `eval` compara a mesma tarefa com e sem a skill. Só entra se ganhar.
5. O projeto adiciona o nome no `cozinha.yaml` e roda `cli/sincronizar-dominios`.

Domínios públicos:

| Domínio | Skills |
|---|---|
| `marketing` | [`funil-de-marketing`](marketing/funil-de-marketing/SKILL.md) (mercado, ICP, personas, canais, topo/meio/fundo, rastreamento e atribuição), [`contexto-de-produto`](marketing/contexto-de-produto/SKILL.md), [`pesquisa-de-cliente`](marketing/pesquisa-de-cliente/SKILL.md), [`benchmark-de-concorrentes`](marketing/benchmark-de-concorrentes/SKILL.md), [`testes-ab`](marketing/testes-ab/SKILL.md), [`criativos-de-anuncio`](marketing/criativos-de-anuncio/SKILL.md), [`conversao-de-pagina`](marketing/conversao-de-pagina/SKILL.md) |
| `posthog` | [`posthog`](posthog/SKILL.md): instrumentação (plano de eventos, nomes, funil, sem dado pessoal, flags, experimentos), prova do evento e leitura pelo MCP |
| `vendas` | [`funil-de-vendas`](vendas/funil-de-vendas/SKILL.md) (PLG × SLG, bow-tie, métricas, funil → pedido de produto), [`onboarding-e-ativacao`](vendas/onboarding-e-ativacao/SKILL.md), [`prevencao-de-churn`](vendas/prevencao-de-churn/SKILL.md), [`precificacao`](vendas/precificacao/SKILL.md) |

As skills `funil-de-*` nasceram de uma aula de funil de vendas
([estudo](../docs/estudo/funil-de-vendas.md)), a pedido do Adrian. As outras são adaptações em
português de skills de [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
(MIT): cada pasta adaptada traz a licença original em `LICENCA.md` e o crédito no fim do `SKILL.md`.
Quem usa cada uma no time de startup está em `times/startup/README.md`. Ainda falta o `eval`
(passo 4). Os bots do time de startup leem o `SKILL.md` direto em `/data/kitchen/dominios/`. Um
projeto de código também pode declarar esses domínios no `cozinha.yaml`.

Os privados estão no `kitchen-dominios`: `qlik` (`projeto-qlik-cloud`, `governanca-linhagem`) e
`tarea` (`image-slide-generator`).
