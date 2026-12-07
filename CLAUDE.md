# kitchen

Repositório da minha cozinha: o fluxo de desenvolvimento com agentes que vale para todos os projetos.

- Responda e escreva em português do Brasil.
- Decisões já tomadas estão em `docs/decisoes.md`. Não as reabra; se algo parecer errado, pergunte.
  Decisão nova entra lá numa rodada datada; ideia para depois entra no Backlog.
- Este repositório vai ser público: nunca coloque aqui dado, segredo ou código de projeto de
  cliente nem do Blotit.

## Onde cada coisa mora

| Pasta | Conteúdo | Instalação |
|---|---|---|
| `skills/` | Skills da cozinha (como trabalhar) | Globais: `cli/instalar-cozinha` liga cada uma em `~/.claude/skills` |
| `dominios/` | Skills de domínio (o que saber sobre uma área) | Por projeto: `cli/sincronizar-dominios` lê o `cozinha.yaml` do projeto |
| `agentes/` | Definição de cada papel da brigada | Brief dos agentes no OpenBot ou no Claude Code |
| `times/` | Times à parte da brigada (ex.: `startup`), com papéis e dados de teste. Time com dado pessoal fica num repositório privado irmão (`kitchen-loja`) | `cli/gerar-importacao-time <time>` gera o .zip do OpenBot |
| `modelos/` | Modelos para um projeto novo (`cozinha.yaml`, `labels.json`) | Copiar o `cozinha.yaml`; labels com `cli/padronizar-labels` |
| `cli/` | Scripts determinísticos da cozinha | Rodar daqui |
| `metricas/` | Definição das métricas de confiança (o registro fica no servidor) | — |
| `docs/` | Desenho, decisões, estudos e prompts; comece por `docs/comece-aqui.md` | — |

## Regras para mudar a cozinha

- Trabalho mecânico vai para script em `cli/` ou dentro da skill; o `SKILL.md` fica enxuto.
- Erro que um agente repete vira regra com quem a garanta (script, lint, teste), não mais texto.
- Skill nova de domínio: issue → aprovação do Adrian → playbook `eval` do pstack → `dominios/`.
- Depois de mudar `docs/cozinha-estrutura.desenho.json`, regere o desenho e exporte o PNG com a
  skill `desenho`.

## Anotar dúvidas

Quando o Adrian tirar uma dúvida sobre como a cozinha funciona, acrescente a pergunta e a resposta
curta em `docs/estudo/perguntas-e-respostas.md`, na seção do tema.
