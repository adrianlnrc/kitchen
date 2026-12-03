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

Ainda não há domínios públicos. Os privados estão no `kitchen-dominios`: `qlik`
(`projeto-qlik-cloud`, `governanca-linhagem`) e `tarea` (`image-slide-generator`).
