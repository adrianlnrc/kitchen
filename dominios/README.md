# Biblioteca de domínio

Uma pasta por área de conhecimento (Qlik, Supabase, LGPD…), cada uma uma skill com `SKILL.md`.
Elas **não** são globais: um projeto declara as que usa no `cozinha.yaml` e
`cli/sincronizar-dominios <projeto>` copia só essas para `<projeto>/.claude/skills/`.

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

Ainda não há domínios aqui. Os candidatos (`projeto-qlik-cloud`, `governanca-linhagem`) hoje são
globais em `~/.claude/skills` e serão migrados quando forem usados num projeto da cozinha.
